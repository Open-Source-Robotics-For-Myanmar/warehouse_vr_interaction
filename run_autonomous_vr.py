#!/usr/bin/env python3
"""Run the autonomous warehouse and web dashboard with the VRRobotics viewer."""

from __future__ import annotations

import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
VR = ROOT / "openxr_developers" / "openxr_ws" / "VRRobotics"
RUN_WAREHOUSE = ROOT / "run_warehouse.py"


def main() -> int:
    plugin_dir = (VR / "build_wayland" if
                  (VR / "build_wayland/libGazeboOpenXR.so").exists() else VR / "build")
    gui_source = VR / "simulators/gazebo_harmonic/config/gui.config"
    app_profile = VR / "profiles/app.yaml"
    required = (
        RUN_WAREHOUSE,
        gui_source,
        app_profile,
        plugin_dir / "libGazeboOpenXR.so",
        plugin_dir / "libVRGrab.so",
    )
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        print("Missing required file(s): " + ", ".join(missing), file=sys.stderr)
        print("Build the VRRobotics plugin first; see .docker/03_how_to_build_n_run_vr_app.md.",
              file=sys.stderr)
        return 2

    with tempfile.TemporaryDirectory(prefix="warehouse_vr_") as temp_dir:
        temp = Path(temp_dir)
        profiles = temp / "profiles"
        profiles.mkdir()
        for name in ("bindings", "devices", "requirements"):
            source = VR / "profiles" / name
            if source.exists():
                (profiles / name).symlink_to(source, target_is_directory=True)

        # Keep VR locomotion and selection, but do not let the headset grab or
        # move the autonomous forklift and its load.
        profile_text = app_profile.read_text(encoding="utf-8")
        profile_text = re.sub(
            r"(?m)^(\s*grasping:\s*)true(\s*(?:#.*)?)$",
            r"\1false\2", profile_text)
        (profiles / "app.yaml").write_text(profile_text, encoding="utf-8")

        # The warehouse launcher passes this config to its Gazebo GUI process.
        gui_config = temp / "gui.config"
        shutil.copy2(gui_source, gui_config)

        env = os.environ.copy()
        env["GZ_OPENXR_PROFILE"] = str(profiles / "app.yaml")
        env["GZ_GUI_PLUGIN_PATH"] = os.pathsep.join(
            filter(None, (str(plugin_dir), env.get("GZ_GUI_PLUGIN_PATH"))))
        env["GZ_SIM_SYSTEM_PLUGIN_PATH"] = os.pathsep.join(
            filter(None, (str(plugin_dir), env.get("GZ_SIM_SYSTEM_PLUGIN_PATH"))))
        env["WAREHOUSE_GZ_GUI_CONFIG"] = str(gui_config)

        print("Starting autonomous warehouse with web dashboard and VR viewer.", flush=True)
        print("Warehouse dashboard: http://localhost:8765", flush=True)
        print("Connect the OpenXR runtime, then press Start VR in the Gazebo window.", flush=True)
        try:
            return subprocess.run(
                [sys.executable, str(RUN_WAREHOUSE), *sys.argv[1:]],
                env=env, check=False).returncode
        except KeyboardInterrupt:
            return 130


if __name__ == "__main__":
    raise SystemExit(main())
