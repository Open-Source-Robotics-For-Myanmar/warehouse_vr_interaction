#!/usr/bin/env python3
"""Run the VRRobotics Gazebo Harmonic VR simulation in its Gazebo viewer."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parent
VR = ROOT / "openxr_developers" / "openxr_ws" / "VRRobotics"
WORLD = VR / "simulators" / "gazebo_harmonic" / "worlds" / "vr_interaction.sdf"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Start the VRRobotics VR simulation in its Gazebo viewer.",
        epilog="Arguments after -- are passed to gz sim.")
    parser.add_argument(
        "--gpu", choices=("auto", "cpu", "nvidia"), default="auto",
        help="Graphics device: auto-detect (default), force CPU/software, or require NVIDIA.")
    parser.add_argument("args", nargs=argparse.REMAINDER,
                        help="gz sim arguments (put them after --)")
    parsed = parser.parse_args()
    sim_args = parsed.args
    if sim_args[:1] == ["--"]:
        sim_args = sim_args[1:]

    gui_config = VR / "simulators/gazebo_harmonic/config/gui.config"
    plugin_dir = (VR / "build_wayland" if
                  (VR / "build_wayland/libGazeboOpenXR.so").exists() else VR / "build")
    required = (
        gui_config,
        WORLD,
        plugin_dir / "libGazeboOpenXR.so",
        plugin_dir / "libVRGrab.so",
        VR / "profiles" / "app.yaml",
    )
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        parser.error("missing required file(s): " + ", ".join(missing)
                     + ". Build VRRobotics first; see its README.")
    if shutil.which("gz") is None:
        parser.error("The Gazebo (gz) command is required. Source the Gazebo environment first.")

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
    env["GZ_SIM_SYSTEM_PLUGIN_PATH"] = os.pathsep.join(
        filter(None, (str(plugin_dir), env.get("GZ_SIM_SYSTEM_PLUGIN_PATH"))))

    # Keep Gazebo's per-user GUI configuration isolated.
    with tempfile.TemporaryDirectory(prefix="vrrobotics_run_") as temp_dir:
        temporary_home = Path(temp_dir)
        gz_config = temporary_home / ".gz" / "sim"
        gz_config.mkdir(parents=True)
        shutil.copy2(gui_config, gz_config / "gui.config")
        env["GZ_HOMEDIR"] = str(temporary_home)
        env["GZ_OPENXR_PROFILE"] = str(VR / "profiles" / "app.yaml")

        command = [
            "gz", "sim", "--force-version", "8", "-v", "4",
            "--gui-config", str(gz_config / "gui.config"),
            str(WORLD), *sim_args,
        ]
        print("Starting VRRobotics VR simulation in its Gazebo viewer.", flush=True)
        print("Start/connect the OpenXR runtime before pressing Start VR in Gazebo.", flush=True)
        try:
            return subprocess.run(command, env=env, check=False).returncode
        except KeyboardInterrupt:
            return 130


if __name__ == "__main__":
    raise SystemExit(main())
