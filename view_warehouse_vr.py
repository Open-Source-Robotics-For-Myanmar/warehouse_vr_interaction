#!/usr/bin/env python3
"""Open the warehouse SDF in Gazebo with the separate VRRobotics plugins."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
WAREHOUSE = ROOT / "Autonomous-Warehouse-Simulation" / "loading_dock_warehouse"
VR = ROOT / "openxr_developers" / "openxr_ws" / "VRRobotics"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--world", type=Path, default=WAREHOUSE / "warehouse_world.sdf",
                        help="Warehouse SDF to open (default: warehouse_world.sdf)")
    args = parser.parse_args()

    world_path = args.world.expanduser().resolve()
    gui_config = VR / "simulators/gazebo_harmonic/config/gui.config"
    plugin_dir = (VR / "build_wayland" if
                  (VR / "build_wayland/libGazeboOpenXR.so").exists() else VR / "build")
    required = (world_path, gui_config, plugin_dir / "libGazeboOpenXR.so",
                plugin_dir / "libVRGrab.so")
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        parser.error("missing required file(s): " + ", ".join(missing)
                     + ". Build VRRobotics first; see its README.")
    if shutil.which("gz") is None:
        parser.error("Gazebo Harmonic command `gz` was not found; source the Gazebo environment first.")

    tree = ET.parse(world_path)
    world = tree.getroot().find("world")
    if world is None:
        parser.error(f"no <world> element in {world_path}")
    if not any(plugin.get("filename") == "VRGrab" for plugin in world.findall("plugin")):
        ET.SubElement(world, "plugin", {
            "filename": "VRGrab",
            "name": "xr::VRGrabSystem",
        })

    with tempfile.TemporaryDirectory(prefix="warehouse_vr_") as temp_dir:
        temporary_home = Path(temp_dir) / "gz_home"
        (temporary_home / ".gz").mkdir(parents=True)
        runtime_world = Path(temp_dir) / world_path.name
        tree.write(runtime_world, encoding="utf-8", xml_declaration=True)

        env = os.environ.copy()
        if env.get("XDG_SESSION_TYPE", "").lower() == "wayland":
            # Gazebo's Ogre2 GUI renderer uses GLX, so Qt must create the context
            # on XWayland for Ogre and the OpenXR plugin to share it.
            env["QT_QPA_PLATFORM"] = "xcb"
            env["QT_XCB_GL_INTEGRATION"] = "xcb_glx"
        # Gazebo writes its default log and GUI state under GZ_HOMEDIR. Keep
        # those writes out of a possibly read-only ~/.gz directory.
        env.setdefault("XDG_CONFIG_HOME", str(Path.home() / ".config"))
        env["HOME"] = str(temporary_home)
        env["GZ_HOMEDIR"] = str(temporary_home)
        env["GZ_GUI_PLUGIN_PATH"] = os.pathsep.join(
            filter(None, (str(plugin_dir), env.get("GZ_GUI_PLUGIN_PATH"))))
        env["GZ_SIM_SYSTEM_PLUGIN_PATH"] = os.pathsep.join(
            filter(None, (str(plugin_dir), env.get("GZ_SIM_SYSTEM_PLUGIN_PATH"))))
        env["GZ_SIM_RESOURCE_PATH"] = os.pathsep.join(
            filter(None, (str(world_path.parent), env.get("GZ_SIM_RESOURCE_PATH"))))
        env["GZ_OPENXR_PROFILE"] = str(VR / "profiles/app.yaml")
        env["GZ_PARTITION"] = "warehouse_vr_" + str(os.getpid())

        # Match the VRRobotics launcher on hybrid Intel/NVIDIA systems so
        # Gazebo's GLX context and WiVRn use the same GPU.
        nvidia_smi = shutil.which("nvidia-smi")
        gpu_probe = (
            subprocess.run([nvidia_smi, "-L"], stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, text=True, check=False)
            if nvidia_smi is not None else None
        )
        nvidia_available = gpu_probe is not None and any(
            line.startswith("GPU ") for line in gpu_probe.stdout.splitlines())
        if (Path("/proc/driver/nvidia/version").is_file() and nvidia_available
                and not env.get("__GLX_VENDOR_LIBRARY_NAME")):
            env["__NV_PRIME_RENDER_OFFLOAD"] = "1"
            env["__GLX_VENDOR_LIBRARY_NAME"] = "nvidia"

        command = ["gz", "sim", "--force-version", "8", "-v", "4",
                   "--gui-config", str(gui_config), str(runtime_world)]
        print("Starting the warehouse world with Gazebo VRRobotics.", flush=True)
        print("This standalone viewer does not start ROS 2, Nav2, SLAM, or the warehouse dashboard.",
              flush=True)
        print("Close Gazebo or press Ctrl+C here to stop.", flush=True)
        try:
            return subprocess.run(command, env=env, check=False).returncode
        except KeyboardInterrupt:
            return 130


if __name__ == "__main__":
    raise SystemExit(main())
