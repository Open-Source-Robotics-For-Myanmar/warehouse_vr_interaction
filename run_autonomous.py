#!/usr/bin/env python3
"""Run the autonomous warehouse stack with VRRobotics in its Gazebo viewer."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
WAREHOUSE = ROOT / "Autonomous-Warehouse-Simulation" / "loading_dock_warehouse"
VR = ROOT / "openxr_developers" / "openxr_ws" / "VRRobotics"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Start the warehouse ROS 2/Nav2/SLAM demo with VR enabled.",
        epilog="Arguments after -- are passed to auto_pick_and_place.py.")
    parser.add_argument(
        "--gpu", choices=("auto", "cpu", "nvidia"), default="auto",
        help="Graphics device: auto-detect (default), force CPU/software, or require NVIDIA.")
    parser.add_argument("args", nargs=argparse.REMAINDER,
                        help="warehouse launcher arguments (put them after --)")
    parsed = parser.parse_args()
    warehouse_args = parsed.args
    if warehouse_args[:1] == ["--"]:
        warehouse_args = warehouse_args[1:]
    if not warehouse_args:
        warehouse_args = ["--forklift", "v2", "--web", "--camera-quality", "compact"]
    render_backend = next(
        (arg.split("=", 1)[1] for arg in warehouse_args
         if arg.startswith("--render-backend=")),
        None)
    if render_backend is None and "--render-backend" in warehouse_args:
        index = warehouse_args.index("--render-backend")
        if index + 1 < len(warehouse_args):
            render_backend = warehouse_args[index + 1]
    required_backend = {"cpu": "software", "nvidia": "system"}.get(parsed.gpu)
    if (render_backend is not None and required_backend is not None
            and render_backend != required_backend):
        parser.error(
            f"--gpu {parsed.gpu} requires --render-backend {required_backend}; "
            f"got {render_backend}.")
    if render_backend is None:
        warehouse_args += [
            "--render-backend",
            required_backend if required_backend is not None else "system"]
    if "--rviz-only" in warehouse_args or "--performance" in warehouse_args:
        parser.error("VR needs Gazebo's GUI; remove --rviz-only/--performance.")

    gui_config = VR / "simulators/gazebo_harmonic/config/gui.config"
    plugin_dir = (VR / "build_wayland" if
                  (VR / "build_wayland/libGazeboOpenXR.so").exists() else VR / "build")
    main_launcher = WAREHOUSE / "auto_pick_and_place.py"
    required = (gui_config, main_launcher, plugin_dir / "libGazeboOpenXR.so")
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        parser.error("missing required file(s): " + ", ".join(missing)
                     + ". Build VRRobotics first; see its README.")
    if shutil.which("gz") is None or shutil.which("ros2") is None:
        parser.error("Gazebo and ROS 2 commands are required. Source the ROS Jazzy environment first.")

    env = os.environ.copy()
    if env.get("XDG_SESSION_TYPE", "").lower() == "wayland":
        # Gazebo's Ogre2 GUI renderer uses GLX, so Qt must create the context
        # on XWayland for Ogre and the OpenXR plugin to share it.
        env["QT_QPA_PLATFORM"] = "xcb"
        env["QT_XCB_GL_INTEGRATION"] = "xcb_glx"

    nvidia_smi = shutil.which("nvidia-smi")
    gpu_probe = None
    if parsed.gpu != "cpu" and nvidia_smi is not None:
        gpu_probe = subprocess.run(
            [nvidia_smi, "-L"], stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, text=True, check=False)
    nvidia_available = (
        Path("/proc/driver/nvidia/version").is_file()
        and gpu_probe is not None
        and gpu_probe.returncode == 0
        and any(line.startswith("GPU ") for line in gpu_probe.stdout.splitlines())
    )
    if parsed.gpu == "nvidia" and not nvidia_available:
        parser.error(
            "--gpu nvidia requested, but the NVIDIA driver did not expose a "
            "usable GPU to nvidia-smi. Check driver initialization and firmware.")
    if parsed.gpu == "cpu":
        env.pop("__NV_PRIME_RENDER_OFFLOAD", None)
        env.pop("__GLX_VENDOR_LIBRARY_NAME", None)
        env.pop("GALLIUM_DRIVER", None)
        env.pop("MESA_LOADER_DRIVER_OVERRIDE", None)
        env.pop("MESA_D3D12_DEFAULT_ADAPTER_NAME", None)
        env["LIBGL_ALWAYS_SOFTWARE"] = "1"
        print("Graphics mode: CPU software rendering; VR headset rendering may be unavailable.",
              flush=True)
    elif parsed.gpu == "nvidia" or (
            parsed.gpu == "auto" and nvidia_available):
        env.pop("LIBGL_ALWAYS_SOFTWARE", None)
        env.pop("GALLIUM_DRIVER", None)
        env.pop("MESA_LOADER_DRIVER_OVERRIDE", None)
        env.pop("MESA_D3D12_DEFAULT_ADAPTER_NAME", None)
        env["__NV_PRIME_RENDER_OFFLOAD"] = "1"
        env["__GLX_VENDOR_LIBRARY_NAME"] = "nvidia"
        print("Graphics mode: NVIDIA hardware rendering.", flush=True)
    else:
        print("Graphics mode: system default.", flush=True)

    env["GZ_GUI_PLUGIN_PATH"] = os.pathsep.join(
        filter(None, (str(plugin_dir), env.get("GZ_GUI_PLUGIN_PATH"))))
    env["GZ_SIM_RESOURCE_PATH"] = os.pathsep.join(
        filter(None, (str(WAREHOUSE), env.get("GZ_SIM_RESOURCE_PATH"))))

    # Keep Gazebo's per-user GUI configuration isolated. The warehouse
    # launcher starts `gz sim -g`, which reads this GZ_HOMEDIR config.
    with tempfile.TemporaryDirectory(prefix="warehouse_vr_run_") as temp_dir:
        temporary_home = Path(temp_dir)
        gz_config = temporary_home / ".gz" / "sim"
        gz_config.mkdir(parents=True)
        shutil.copy2(gui_config, gz_config / "gui.config")
        env["GZ_HOMEDIR"] = str(temporary_home)

        # Copy VR profile files so this run can disable object grabs while
        # Nav2 is commanding the forklift and its active load.
        temporary_profiles = temporary_home / "vr_profiles"
        shutil.copytree(VR / "profiles", temporary_profiles)
        profile = temporary_profiles / "app.yaml"
        profile_text = profile.read_text(encoding="utf-8")
        updated, count = re.subn(r"(?m)^(\s*grasping:\s*)true(\s*(?:#.*)?)$",
                                 r"\1false\2", profile_text, count=1)
        if count != 1:
            parser.error(f"could not disable VR grabbing in copied profile {profile}")
        profile.write_text(updated, encoding="utf-8")
        env["GZ_OPENXR_PROFILE"] = str(profile)

        command = [sys.executable, str(main_launcher), *warehouse_args]
        print("Starting autonomous warehouse with VR enabled in its Gazebo viewer.", flush=True)
        print("Start/connect the OpenXR runtime before pressing Start VR in Gazebo.", flush=True)
        print("VR grabbing is disabled during this autonomous run.", flush=True)
        print("Warehouse dashboard: http://localhost:8765 (when --web is enabled).", flush=True)
        try:
            return subprocess.run(command, cwd=WAREHOUSE, env=env, check=False).returncode
        except KeyboardInterrupt:
            return 130


if __name__ == "__main__":
    raise SystemExit(main())
