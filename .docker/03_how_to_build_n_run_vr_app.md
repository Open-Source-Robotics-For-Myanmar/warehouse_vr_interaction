# $\color{#00c853}{\text{VR App တည်ဆောက်ခြင်းနှင့် Run နည်း}}$

ဤစာရွက်သည် `romrobotics/warehouse_vr_interaction_builder:ubuntu24` image ကို
သုံးပြီး VRRobotics Gazebo OpenXR plugin ကို build လုပ်ပြီး `run_vr.py` ဖြင့်
VR simulation ကို run ပုံကို ဖော်ပြသည်။ Repo ကို container ထဲရှိ
`/home/mr_robot/Desktop/Git/warehouse_vr_interaction` တွင် mount လုပ်သည်။

## $\color{red}{\text{Image ရှိကြောင်း စစ်ဆေးခြင်း}}$

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
docker image inspect romrobotics/warehouse_vr_interaction_builder:ubuntu24 >/dev/null && echo "image OK"
```

Image မရှိသေးပါက `.docker/01_how_to_build_docker_image.md` အတိုင်း တည်ဆောက်ပါ။

## $\color{red}{\text{VR Plugin တည်ဆောက်ခြင်း}}$

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
docker run --rm \
  --user "$(id -u):$(id -g)" \
  -e HOME=/home/mr_robot \
  -v "$PWD:/home/mr_robot/Desktop/Git/warehouse_vr_interaction" \
  -w /home/mr_robot/Desktop/Git/warehouse_vr_interaction/openxr_developers \
  --entrypoint /bin/bash \
  romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  -lc 'unset PYTHONPATH PYTHONHOME && cmake -S openxr_ws/VRRobotics -B openxr_ws/VRRobotics/build_wayland -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=OFF && cmake --build openxr_ws/VRRobotics/build_wayland -j"$(nproc)"'
```

ရလဒ်:

```text
openxr_developers/openxr_ws/VRRobotics/build_wayland/libGazeboOpenXR.so
openxr_developers/openxr_ws/VRRobotics/build_wayland/libVRGrab.so
```

## $\color{red}{\text{Host OpenXR Runtime ကို အရင် Run ခြင်း}}$

အောက်ပါအဆင့်တွေကို အစဉ်လိုက် လုပ်ပါ။ `docker run` ကို နောက်ဆုံးမှ လုပ်ရမည်။

**အဆင့် ၁ — Host မှာ WiVRn server/dashboard ကို အရင်ဆုံး run ပါ**

```bash
flatpak run --unset-env=LD_PRELOAD io.github.wivrn.wivrn >/tmp/wivrn.log 2>&1 &
sleep 3
pgrep -af wivrn
```

`pgrep -af wivrn` မှာ WiVRn process ပေါ်နေကြောင်း စစ်ပါ။ မပေါ်ပါက `/tmp/wivrn.log` ကို ကြည့်ပြီး WiVRn server ကို အရင်ပြင်ပါ။

**အဆင့် ၂ — Quest headset ကို Wi-Fi သို့မဟုတ် USB ဖြင့် ချိတ်ပါ**

Quest headset ထဲက WiVRn client ကို ဖွင့်ပြီး host WiVRn dashboard နှင့် ချိတ်ဆက်ပါ။

**အဆင့် ၃ — OpenXR active runtime ဖိုင်ရှိကြောင်း စစ်ပါ**

အောက်ပါ command က `$HOME/.config/openxr/1/active_runtime.json` ကိုသာ စစ်ပေးတာဖြစ်ပြီး ဖိုင်မရှိပါက နောက်အဆင့်ကို မဆက်ပါနှင့်။

```bash
readlink -f "$HOME/.config/openxr/1/active_runtime.json"
test -f "$HOME/.config/openxr/1/active_runtime.json" && echo "OpenXR runtime OK"
```

`OpenXR runtime OK` မထွက်ပါက WiVRn server နှင့် Quest ချိတ်ဆက်မှုကို ပြန်စစ်ပါ။

အဆင့် ၁ မှ ၃ အထိ အောင်မြင်မှသာ နောက်ဆုံးအဆင့်ဖြစ်တဲ့ `VR App Run ခြင်း` ကို ဆက်လုပ်ပါ။

## $\color{red}{\text{VR App Run ခြင်း}}$

Host မှာ GPU ရှိမရှိနှင့် GPU အမျိုးအစားအလိုက် အောက်ပါနည်းလမ်းများထဲက တစ်ခုကို ရွေးပြီး run ပါ။
`xhost +local:docker` ကို တစ်ကြိမ်သာ run ပြီးရင် ထပ်မလုပ်ရပါ။

### $\color{cyan}{\text{GPU ပါသော host}}$

#### $\color{orange}{\text{NVIDIA GPU}}$

NVIDIA GPU ရှိပြီး NVIDIA Container Toolkit ထည့်ထားသော host အတွက်ဖြစ်သည်။
`--gpus all` နှင့် `NVIDIA_DRIVER_CAPABILITIES=all` ကို ထည့်ပါ။

```bash
# GUI (NVIDIA GPU)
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
  -lc 'export PYTHONPATH="" && source /opt/ros/jazzy/setup.bash && python3 run_vr.py --gpu nvidia'
```

#### $\color{orange}{\text{Intel သို့မဟုတ် AMD GPU}}$

Intel သို့မဟုတ် AMD GPU အတွက် `--gpus all` မသုံးဘဲ `/dev/dri` ကို container ထဲသို့
ထည့်ပေးရသည်။ `/dev/dri/renderD128` ကို ဖတ်နိုင်ဖို့ render node ရဲ့ group ID ကို
`--group-add` ဖြင့် ထည့်ပေးထားသည်။

```bash
# GUI (Intel / AMD GPU)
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
  -lc 'export PYTHONPATH="" && source /opt/ros/jazzy/setup.bash && python3 run_vr.py --gpu auto'
```

### $\color{cyan}{\text{GPU မပါသော host}}$

GPU မရှိသော host (သို့မဟုတ် GPU မသုံးလိုသော case) အတွက် `--gpus all` နှင့်
`/dev/dri` နှစ်ခုလုံးကို မထည့်ဘဲ CPU software rendering ဖြင့် run ပါ။

```bash
# GUI (GPU မပါသော host — CPU software rendering)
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
  -lc 'export PYTHONPATH="" && source /opt/ros/jazzy/setup.bash && python3 run_vr.py --gpu cpu'
```

> **မှတ်ချက်:** NVIDIA GPU မရှိသော host မှာ `--gpus all` ထည့်ရင်
> `failed to discover GPU vendor from CDI: no known GPU vendor found` error ဖြစ်သည်။
> NVIDIA GPU ရှိမရှိကို `nvidia-smi -L` ဖြင့် စစ်နိုင်ပြီး `/dev/dri/renderD*` ရှိမရှိကို
> `ls -l /dev/dri` ဖြင့် စစ်နိုင်သည်။

Gazebo viewer ပေါ်လာပြီးနောက် **Start VR** ကို နှိပ်ပါ။
`--gpu auto` (မူလ)၊ `--gpu cpu` နှင့် `--gpu nvidia` ကို ရွေးနိုင်သည်။
`run_vr.py` နောက်တွင် `--` ထည့်ပြီး `gz sim` argument များ ဆက်ပေးနိုင်သည်။

OpenXR runtime (ဥပမာ WiVRn) အတွက် `$HOME/.config/openxr` နှင့် Flatpak runtime directories များကို
container ထဲသို့ read-only mount လုပ်ထားသည်။
