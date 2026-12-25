#!/usr/bin/env python3
"""Run the autonomous warehouse stack in its Gazebo viewer."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
WAREHOUSE = ROOT / "Autonomous-Warehouse-Simulation" / "loading_dock_warehouse"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Start the warehouse ROS 2/Nav2/SLAM demo.",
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

    main_launcher = WAREHOUSE / "auto_pick_and_place.py"
    if not main_launcher.exists():
        parser.error(f"missing required file: {main_launcher}")
    if shutil.which("gz") is None or shutil.which("ros2") is None:
        parser.error("Gazebo and ROS 2 commands are required. Source the ROS Jazzy environment first.")

    env = os.environ.copy()
    if env.get("XDG_SESSION_TYPE", "").lower() == "wayland":
        # Gazebo's Ogre2 GUI renderer uses GLX, so Qt must create the context
        # on XWayland.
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
        print("Graphics mode: CPU software rendering.", flush=True)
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

    env["GZ_SIM_RESOURCE_PATH"] = os.pathsep.join(
        filter(None, (str(WAREHOUSE), env.get("GZ_SIM_RESOURCE_PATH"))))

    command = [sys.executable, str(main_launcher), *warehouse_args]
    print("Starting autonomous warehouse in its Gazebo viewer.", flush=True)
    print("Warehouse dashboard: http://localhost:8765 (when --web is enabled).", flush=True)
    try:
        return subprocess.run(command, cwd=WAREHOUSE, env=env, check=False).returncode
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
