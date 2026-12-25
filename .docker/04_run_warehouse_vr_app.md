# $\color{#00c853}{\text{Warehouse Auto နှင့် Web ကို VR ဖြင့် Run ခြင်း}}$

ဤစာရွက်သည် `romrobotics/warehouse_vr_interaction_builder:ubuntu24` image ကို
သုံးပြီး autonomous warehouse simulation၊ web dashboard နှင့် VR viewer ကို
တစ်ပြိုင်နက် run ပုံကို ဖော်ပြသည်။ Repo ကို container ထဲရှိ
`/home/mr_robot/Desktop/Git/warehouse_vr_interaction` တွင် mount လုပ်သည်။

`run_autonomous_vr.py` သည် အောက်ပါအားလုံးကို တစ်ပြိုင်နက် စတင်ပေးသည် —

- Autonomous V2 warehouse (pickup/place၊ Nav2၊ SLAM၊ RViz)
- Web dashboard — `http://localhost:8765`
- Gazebo OpenXR VR viewer — Gazebo OpenXR panel မှ **Start VR** နှိပ်ရန်

VR မှ locomotion ဖြင့် ကြည့်ရှုနိုင်ပြီး forklift ကို Nav2 က ဆက်လက်ထိန်းချုပ်သည်။
VR object grabbing ကို ပိတ်ထားသဖြင့် headset ဖြင့် forklift သို့မဟုတ် ၎င်း၏
တင်ဆောင်ထားသော load ကို ရွှေ့၍မရပါ။

## $\color{red}{\text{Image ရှိကြောင်း စစ်ဆေးခြင်း}}$

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
docker image inspect romrobotics/warehouse_vr_interaction_builder:ubuntu24 >/dev/null && echo "image OK"
```

Image မရှိသေးပါက `.docker/01_how_to_build_docker_image.md` အတိုင်း တည်ဆောက်ပါ။

## $\color{red}{\text{VR Plugin ရှိကြောင်း စစ်ဆေးခြင်း}}$

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
test -f openxr_developers/openxr_ws/VRRobotics/build_wayland/libGazeboOpenXR.so \
  && test -f openxr_developers/openxr_ws/VRRobotics/build_wayland/libVRGrab.so \
  && echo "VR plugin OK"
```

`VR plugin OK` မထွက်ပါက `.docker/03_how_to_build_n_run_vr_app.md` ထဲက
**VR Plugin တည်ဆောက်ခြင်း** အဆင့်ကို အရင်လုပ်ပါ။

## $\color{red}{\text{Host OpenXR Runtime ကို အရင် Run ခြင်း}}$

အောက်ပါအဆင့်တွေကို အစဉ်လိုက် လုပ်ပါ။ `docker run` ကို နောက်ဆုံးမှ လုပ်ရမည်။

**အဆင့် ၁ — Host မှာ WiVRn server/dashboard ကို အရင်ဆုံး run ပါ**

```bash
flatpak run --unset-env=LD_PRELOAD io.github.wivrn.wivrn >/tmp/wivrn.log 2>&1 &
sleep 3
pgrep -af wivrn
```

`pgrep -af wivrn` မှာ WiVRn process ပေါ်နေကြောင်း စစ်ပါ။ မပေါ်ပါက
`/tmp/wivrn.log` ကို ကြည့်ပြီး WiVRn server ကို အရင်ပြင်ပါ။

**အဆင့် ၂ — Quest headset ကို Wi-Fi သို့မဟုတ် USB ဖြင့် ချိတ်ပါ**

Quest headset ထဲက WiVRn client ကို ဖွင့်ပြီး host WiVRn dashboard နှင့်
ချိတ်ဆက်ပါ။

**အဆင့် ၃ — OpenXR active runtime ဖိုင်ရှိကြောင်း စစ်ပါ**

```bash
readlink -f "$HOME/.config/openxr/1/active_runtime.json"
test -f "$HOME/.config/openxr/1/active_runtime.json" && echo "OpenXR runtime OK"
```

`OpenXR runtime OK` မထွက်ပါက WiVRn server နှင့် Quest ချိတ်ဆက်မှုကို ပြန်စစ်ပါ။

## $\color{red}{\text{Warehouse Auto နှင့် Web ကို VR ဖြင့် Run ခြင်း}}$

Host မှာ GPU ရှိမရှိနှင့် GPU အမျိုးအစားအလိုက် အောက်ပါနည်းလမ်းများထဲက
တစ်ခုကို ရွေးပြီး run ပါ။ `xhost +local:docker` ကို တစ်ကြိမ်သာ run ပြီးရင်
ထပ်မလုပ်ရပါ။

### $\color{cyan}{\text{GPU ပါသော host}}$

#### $\color{orange}{\text{NVIDIA GPU}}$

NVIDIA GPU ရှိပြီး NVIDIA Container Toolkit ထည့်ထားသော host အတွက်ဖြစ်သည်။
`--gpus all` နှင့် `NVIDIA_DRIVER_CAPABILITIES=all` ကို ထည့်ပါ။

```bash
# GUI
cd ~/Desktop/Git/warehouse_vr_interaction
xhost +local:docker
docker run --rm -it \
  --network host \
  --gpus all \
  --user "$(id -u):$(id -g)" \
  -e DISPLAY="$DISPLAY" \
  -e XAUTHORITY="${XAUTHORITY:-$HOME/.Xauthority}" \
  -e HOME=/home/mr_robot \
  -e XDG_RUNTIME_DIR="$XDG_RUNTIME_DIR" \
  -e NVIDIA_DRIVER_CAPABILITIES=all \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v "$XDG_RUNTIME_DIR:$XDG_RUNTIME_DIR" \
  -v "$HOME/.config/openxr:/home/mr_robot/.config/openxr:ro" \
  -v "/var/lib/flatpak:/var/lib/flatpak:ro" \
  -v "$HOME/.local/share/flatpak:$HOME/.local/share/flatpak:ro" \
  -v "$PWD:/home/mr_robot/Desktop/Git/warehouse_vr_interaction" \
  -w /home/mr_robot/Desktop/Git/warehouse_vr_interaction \
  --entrypoint /bin/bash \
  romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  -lc 'export PYTHONPATH="" && source /opt/ros/jazzy/setup.bash && python3 run_autonomous_vr.py --gpu nvidia -- --forklift v2 --web --camera-quality compact'
```

#### $\color{orange}{\text{Intel သို့မဟုတ် AMD GPU}}$

Intel သို့မဟုတ် AMD GPU အတွက် `--gpus all` မသုံးဘဲ `/dev/dri` ကို
container ထဲသို့ ထည့်ပေးရသည်။ `/dev/dri/renderD128` ကို ဖတ်နိုင်ဖို့
render node ရဲ့ group ID ကို `--group-add` ဖြင့် ထည့်ပေးထားသည်။

```bash
# GUI
cd ~/Desktop/Git/warehouse_vr_interaction
xhost +local:docker
docker run --rm -it \
  --network host \
  --device /dev/dri:/dev/dri \
  --group-add "$(stat -c %g /dev/dri/renderD128)" \
  --user "$(id -u):$(id -g)" \
  -e DISPLAY="$DISPLAY" \
  -e XAUTHORITY="${XAUTHORITY:-$HOME/.Xauthority}" \
  -e HOME=/home/mr_robot \
  -e XDG_RUNTIME_DIR="$XDG_RUNTIME_DIR" \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v "$XDG_RUNTIME_DIR:$XDG_RUNTIME_DIR" \
  -v "$HOME/.config/openxr:/home/mr_robot/.config/openxr:ro" \
  -v "/var/lib/flatpak:/var/lib/flatpak:ro" \
  -v "$HOME/.local/share/flatpak:$HOME/.local/share/flatpak:ro" \
  -v "$PWD:/home/mr_robot/Desktop/Git/warehouse_vr_interaction" \
  -w /home/mr_robot/Desktop/Git/warehouse_vr_interaction \
  --entrypoint /bin/bash \
  romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  -lc 'export PYTHONPATH="" && source /opt/ros/jazzy/setup.bash && python3 run_autonomous_vr.py --gpu auto -- --forklift v2 --web --camera-quality compact'
```

### $\color{cyan}{\text{GPU မပါသော host}}$

GPU မရှိသော host (သို့မဟုတ် GPU မသုံးလိုသော case) အတွက် `--gpus all` နှင့်
`/dev/dri` နှစ်ခုလုံးကို မထည့်ဘဲ CPU software rendering ဖြင့် run ပါ။
Web dashboard နှင့် Gazebo desktop viewer ကို သုံးနိုင်သော်လည်း VR headset
stereo rendering သည် အာမမခံပါ။

```bash
# GUI
cd ~/Desktop/Git/warehouse_vr_interaction
xhost +local:docker
docker run --rm -it \
  --network host \
  --user "$(id -u):$(id -g)" \
  -e DISPLAY="$DISPLAY" \
  -e XAUTHORITY="${XAUTHORITY:-$HOME/.Xauthority}" \
  -e HOME=/home/mr_robot \
  -e XDG_RUNTIME_DIR="$XDG_RUNTIME_DIR" \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v "$XDG_RUNTIME_DIR:$XDG_RUNTIME_DIR" \
  -v "$HOME/.config/openxr:/home/mr_robot/.config/openxr:ro" \
  -v "/var/lib/flatpak:/var/lib/flatpak:ro" \
  -v "$HOME/.local/share/flatpak:$HOME/.local/share/flatpak:ro" \
  -v "$PWD:/home/mr_robot/Desktop/Git/warehouse_vr_interaction" \
  -w /home/mr_robot/Desktop/Git/warehouse_vr_interaction \
  --entrypoint /bin/bash \
  romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  -lc 'export PYTHONPATH="" && source /opt/ros/jazzy/setup.bash && python3 run_autonomous_vr.py --gpu cpu -- --forklift v2 --web --camera-quality compact'
```

> **မှတ်ချက်:** NVIDIA GPU မရှိသော host မှာ `--gpus all` ထည့်ရင်
> `failed to discover GPU vendor from CDI: no known GPU vendor found` error ဖြစ်သည်။
> NVIDIA GPU ရှိမရှိကို `nvidia-smi -L` ဖြင့် စစ်နိုင်ပြီး `/dev/dri/renderD*` ရှိမရှိကို
> `ls -l /dev/dri` ဖြင့် စစ်နိုင်သည်။

## $\color{red}{\text{Run ပြီးနောက် အသုံးပြုခြင်း}}$

- Browser ထဲတွင် `http://localhost:8765` ကို ဖွင့်ပြီး warehouse web dashboard ကို
  ကြည့်ရှု/ထိန်းချုပ်နိုင်သည်။
- Gazebo window ပေါ်လာပြီးနောက် OpenXR runtime (WiVRn) ချိတ်ဆက်ထားကြောင်း
  စစ်ပြီး Gazebo OpenXR panel ထဲက **Start VR** ကို နှိပ်ပါ။
- `run_autonomous_vr.py` နောက်တွင် `--` မပါဘဲ run ပါက မူလအတိုင်း
  `--forklift v2 --web --camera-quality compact --render-backend system`
  (CPU mode တွင် `software`) ကို အသုံးပြုသည်။
- Warehouse launcher argument များကို `--` နောက်တွင် ဆက်ထည့်နိုင်သည်။ ဥပမာ
  `--v2-fast-cruise` ထည့်လိုပါက `run_autonomous_vr.py --gpu auto -- --forklift v2 --web --v2-fast-cruise --camera-quality compact` ကို သုံးပါ။
- `--rviz-only` နှင့် `--performance` ကို VR နှင့် တွဲမသုံးပါနှင့်။ ၎င်း option များတွင်
  Gazebo 3D viewer ပိတ်ထားသဖြင့် OpenXR panel မပေါ်ပါ။

References:
- [`.docker/03_how_to_build_n_run_vr_app.md`](03_how_to_build_n_run_vr_app.md)
- [`run_autonomous_vr.py`](../run_autonomous_vr.py)
- [`run_warehouse.py`](../run_warehouse.py)
