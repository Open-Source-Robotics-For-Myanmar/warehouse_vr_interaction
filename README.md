# Warehouse VR viewer

This small integration project opens the warehouse SDF with the existing
VRRobotics Gazebo GUI plugin. It copies the world to a temporary directory and
adds the VR grab system there, leaving both source projects unchanged.

## Wayland and X11 graphics

The VRRobotics Linux backend supports native Wayland/EGL through the
`XR_MNDX_egl_enable` OpenXR extension and retains GLX for X11. The warehouse
Gazebo Ogre2 GUI renderer requires a current GLX context, so the launchers use
Qt's XCB/GLX integration on Wayland via XWayland. NVIDIA offload is enabled
only when `nvidia-smi` detects a device; a loaded kernel module alone is not
enough to confirm NVIDIA GLX is available.

Build the updated backend once (the existing `build` cache was configured
under a different checkout path, so this uses a fresh build directory):

```bash
cmake -S openxr_developers/openxr_ws/VRRobotics \
  -B openxr_developers/openxr_ws/VRRobotics/build_wayland \
  -DCMAKE_BUILD_TYPE=Release
cmake --build openxr_developers/openxr_ws/VRRobotics/build_wayland -j4
```

## Run VR alongside autonomous operation

Use this launcher to run the actual ROS 2 warehouse mission stack and load
VRRobotics into the Gazebo viewer attached to that same simulation:

```bash
source /opt/ros/jazzy/setup.bash
python3 warehouse_vr/run_autonomous_vr.py
```

This defaults to the V2 web dashboard run, including Gazebo, ROS 2, Nav2, SLAM
and RViz. Start/connect the OpenXR runtime first, then press **Start VR** in
the Gazebo OpenXR panel. The warehouse dashboard is at
`http://localhost:8765`. VR locomotion moves your viewing position; Nav2 keeps
control of the autonomous forklift. VR object grabbing is disabled for this
run so the headset cannot move the forklift or its active load.
OpenXR runtime checks run asynchronously so a slow WiVRn response does not
block Gazebo's event loop.

### Choose CPU or NVIDIA rendering

Select the graphics device before `--`:

```bash
# Software rendering on the CPU (for development or machines without NVIDIA)
python3 warehouse_vr/run_autonomous_vr.py --gpu cpu

# NVIDIA hardware rendering (requires a working NVIDIA driver and visible GPU)
python3 warehouse_vr/run_autonomous_vr.py --gpu nvidia

# Detect an available NVIDIA GPU automatically (default)
python3 warehouse_vr/run_autonomous_vr.py --gpu auto
```

`--gpu cpu` selects Mesa software rendering and disables NVIDIA offload. It is
useful for simulation and development, but VR headset presentation may not
work: WiVRn/OpenXR generally needs a graphics context that can share resources
with its GPU runtime. Use `--gpu nvidia` for VR on a supported NVIDIA system.
That option checks `nvidia-smi` and fails with an explanation if no NVIDIA GPU
is usable. `lspci` can show the card even when its kernel driver has failed to
initialize it; in that case, inspect the kernel log:

```bash
journalctl -b -k | grep -i -E 'nvidia|NVRM|GSP'
```

Make sure the loaded driver, user-space packages, and GSP firmware are from the
same version. On Wayland, Gazebo's Ogre renderer still uses XWayland/GLX; the
selected GPU affects that GLX context and the warehouse rendering processes.

On the current development machine, the RTX 2050 is detected by PCI and bound
to the NVIDIA module, but `nvidia-smi` reports no devices. The kernel log says
`gsp_ga10x.bin` for `580.173.02` is missing: the installed driver packages are
`580.173.02`, while the installed GSP firmware is `580.178.04`. Align the
NVIDIA driver packages and firmware to one version, then reboot. The available
Pop!_OS package candidate is `580.178.04`; the package manager can align the
driver and firmware together:

```bash
sudo apt install nvidia-driver-580-open nvidia-dkms-580-open \
  nvidia-utils-580 nvidia-kernel-common-580
sudo reboot
```

After reboot, verify `nvidia-smi -L` lists the RTX 2050 and the following
reports an NVIDIA renderer before launching with `--gpu nvidia`:

```bash
__NV_PRIME_RENDER_OFFLOAD=1 __GLX_VENDOR_LIBRARY_NAME=nvidia glxinfo -B
```

Warehouse launcher arguments still go after `--`. CPU mode pairs with
`--render-backend software`; NVIDIA mode pairs with `--render-backend system`.
For example:

```bash
python3 warehouse_vr/run_autonomous_vr.py --gpu nvidia -- --forklift v2 --web
```

You can pass options to the warehouse launcher after `--`, for example:

```bash
python3 warehouse_vr/run_autonomous_vr.py -- --forklift v2 --web --camera-quality compact
```

The launcher writes a temporary Gazebo GUI configuration and temporary VR
profile, so neither source project needs local edits. It uses the
`build_wayland` plugin when present, falling back to `build`.

`view_warehouse_vr.py` below remains a standalone, non-ROS viewer for inspecting
an SDF. Do not run it at the same time as the autonomous launcher expecting it
to attach to that running simulation.

## Start

For standalone SDF viewing on the Linux machine that has Gazebo and the headset
runtime installed:

```bash
source /opt/ros/jazzy/setup.bash
python3 warehouse_vr/view_warehouse_vr.py
```

Start the OpenXR runtime (for example, WiVRn) before launching. VRRobotics must
already be built; see the build steps above. You can open another SDF with:

```bash
python3 warehouse_vr/view_warehouse_vr.py --world path/to/warehouse.sdf
```

This starts one Gazebo simulation containing the warehouse and VR GUI, without
ROS 2, Nav2, SLAM, RViz, or the browser dashboard.
