# $\color{#00c853}{\text{Warehouse VR ကြည့်ရှုကိရိယာ}}$

ဤ integration project သည် ရှိပြီးသား VRRobotics Gazebo GUI plugin ဖြင့်
warehouse SDF ကို ဖွင့်ပေးသည်။ World ကို ယာယီ directory တစ်ခုသို့ ကူးယူပြီး
ထိုနေရာတွင် VR grab system ကို ထည့်သွင်းသဖြင့် မူရင်း source project နှစ်ခုကို
ပြောင်းလဲခြင်းမရှိပါ။

## $\color{red}{\text{Wayland နှင့် X11 ဂရပ်ဖစ်}}$

VRRobotics Linux backend သည် `XR_MNDX_egl_enable` OpenXR extension မှတစ်ဆင့်
native Wayland/EGL ကို ပံ့ပိုးပြီး X11 အတွက် GLX ကိုလည်း ဆက်လက်အသုံးပြုသည်။
Warehouse Gazebo Ogre2 GUI renderer သည် လက်ရှိ GLX context တစ်ခု လိုအပ်သောကြောင့်
launcher များသည် Wayland ပေါ်တွင် XWayland မှတစ်ဆင့် Qt ၏ XCB/GLX integration
ကို အသုံးပြုသည်။ `nvidia-smi` က device ကို တွေ့ရှိမှသာ NVIDIA offload ကို
ဖွင့်သည်။ Kernel module တင်ထားရုံဖြင့် NVIDIA GLX ရရှိနိုင်ကြောင်း အတည်ပြုရန်
မလုံလောက်ပါ။

ပြင်ဆင်ထားသော backend ကို တစ်ကြိမ် build လုပ်ပါ။ လက်ရှိ `build` cache ကို
အခြား checkout path အတွက် configure လုပ်ထားသောကြောင့် ဤနေရာတွင် build
directory အသစ်ကို အသုံးပြုသည်။

```bash
# CLI
cmake -S openxr_developers/openxr_ws/VRRobotics \
  -B openxr_developers/openxr_ws/VRRobotics/build_wayland \
  -DCMAKE_BUILD_TYPE=Release
cmake --build openxr_developers/openxr_ws/VRRobotics/build_wayland -j4
```

## $\color{red}{\text{Autonomous operation နှင့်အတူ VR ကို run ခြင်း}}$

တကယ့် ROS 2 warehouse mission stack ကို run ပြီး ထို simulation နှင့်
ချိတ်ဆက်ထားသော Gazebo viewer ထဲသို့ VRRobotics ကို ထည့်သွင်းရန် ဤ launcher ကို
အသုံးပြုပါ။

```bash
# ROS 2 ပတ်ဝန်းကျင်ကို ဖွင့်ရန်
source /opt/ros/jazzy/setup.bash
```

```bash
# GUI
python3 run_autonomous_vr.py
```

မူလအတိုင်း Gazebo၊ ROS 2၊ Nav2၊ SLAM နှင့် RViz ပါဝင်သော V2 web dashboard ကို
run သည်။ ဦးစွာ OpenXR runtime ကို စတင်/ချိတ်ဆက်ပြီးနောက် Gazebo OpenXR panel
ထဲရှိ **Start VR** ကို နှိပ်ပါ။ Warehouse dashboard ကို
`http://localhost:8765` တွင် ဖွင့်နိုင်သည်။ VR locomotion သည် ကြည့်ရှုနေရာကို
ရွှေ့ပေးပြီး autonomous forklift ကိုတော့ Nav2 က ဆက်လက်ထိန်းချုပ်သည်။ ဤ run တွင်
VR object grabbing ကို ပိတ်ထားသဖြင့် headset ဖြင့် forklift သို့မဟုတ် ၎င်း၏
လက်ရှိတင်ဆောင်ထားသော load ကို ရွှေ့၍မရပါ။ OpenXR runtime စစ်ဆေးမှုများကို
asynchronous အနေဖြင့် လုပ်ဆောင်သောကြောင့် WiVRn တုံ့ပြန်မှု နှေးသော်လည်း
Gazebo ၏ event loop ကို မပိတ်ဆို့ပါ။

### $\color{cyan}{\text{CPU သို့မဟုတ် NVIDIA rendering ကို ရွေးချယ်ခြင်း}}$

`--` မတိုင်မီ graphics device ကို ရွေးချယ်ပါ။

```bash
# CPU ပေါ်တွင် software rendering (development သို့မဟုတ် NVIDIA မရှိသော စက်များအတွက်)
python3 run_autonomous_vr.py --gpu cpu

# NVIDIA hardware rendering (အလုပ်လုပ်သော NVIDIA driver နှင့် မြင်နိုင်သော GPU လိုအပ်သည်)
python3 run_autonomous_vr.py --gpu nvidia

# ရရှိနိုင်သော NVIDIA GPU ကို အလိုအလျောက်ရှာဖွေခြင်း (မူလရွေးချယ်မှု)
python3 run_autonomous_vr.py --gpu auto
```

`--gpu cpu` သည် Mesa software rendering ကို ရွေးချယ်ပြီး NVIDIA offload ကို
ပိတ်သည်။ Simulation နှင့် development အတွက် အသုံးဝင်သော်လည်း VR headset တွင်
ပြသမှု အလုပ်မလုပ်နိုင်ပါ။ WiVRn/OpenXR သည် ပုံမှန်အားဖြင့် ၎င်း၏ GPU runtime နှင့်
resource များ မျှဝေနိုင်သော graphics context လိုအပ်သည်။ ပံ့ပိုးထားသော NVIDIA
system တွင် VR အသုံးပြုရန် `--gpu nvidia` ကို ရွေးပါ။ ထို option သည်
`nvidia-smi` ကို စစ်ဆေးပြီး အသုံးပြုနိုင်သော NVIDIA GPU မရှိပါက အကြောင်းပြချက်
ဖော်ပြ၍ ရပ်တန့်သည်။ Kernel driver စတင်မရသော်လည်း `lspci` က card ကို ပြသနိုင်သည်။
ထိုအခြေအနေတွင် kernel log ကို စစ်ဆေးပါ။

```bash
# CLI
journalctl -b -k | grep -i -E 'nvidia|NVRM|GSP'
```

တင်ထားသော driver၊ user-space package များနှင့် GSP firmware တို့သည် version
တူညီကြောင်း သေချာပါစေ။ Wayland ပေါ်တွင် Gazebo ၏ Ogre renderer သည်
XWayland/GLX ကို ဆက်လက်အသုံးပြုသည်။ ရွေးချယ်ထားသော GPU သည် ထို GLX context နှင့်
warehouse rendering process များအပေါ် သက်ရောက်မှုရှိသည်။

လက်ရှိ development စက်တွင် RTX 2050 ကို PCI က တွေ့ရှိပြီး NVIDIA module နှင့်
ချိတ်ဆက်ထားသော်လည်း `nvidia-smi` က device မရှိကြောင်း ပြသည်။ Kernel log တွင်
`580.173.02` အတွက် `gsp_ga10x.bin` ပျောက်နေကြောင်း ဖော်ပြသည်။ ထည့်သွင်းထားသော
driver package များမှာ `580.173.02` ဖြစ်ပြီး GSP firmware မှာ `580.178.04`
ဖြစ်သည်။ NVIDIA driver package များနှင့် firmware ကို version တစ်ခုတည်းဖြစ်အောင်
ညှိပြီးနောက် reboot လုပ်ပါ။ ရရှိနိုင်သော Pop!_OS package candidate သည်
`580.178.04` ဖြစ်ပြီး package manager ဖြင့် driver နှင့် firmware ကို တစ်ပြိုင်နက်
ညှိနိုင်သည်။

```bash
# CLI
sudo apt install nvidia-driver-580-open nvidia-dkms-580-open \
  nvidia-utils-580 nvidia-kernel-common-580
sudo reboot
```

Reboot လုပ်ပြီးနောက် `nvidia-smi -L` တွင် RTX 2050 ပါကြောင်း စစ်ဆေးပါ။
`--gpu nvidia` ဖြင့် launcher မစတင်မီ အောက်ပါ command က NVIDIA renderer ကို
ပြကြောင်းလည်း အတည်ပြုပါ။

```bash
# CLI
__NV_PRIME_RENDER_OFFLOAD=1 __GLX_VENDOR_LIBRARY_NAME=nvidia glxinfo -B
```

Warehouse launcher argument များကို `--` နောက်တွင် ဆက်ထည့်ပါ။ CPU mode တွင်
`--render-backend software` ကို အသုံးပြုပြီး NVIDIA mode တွင်
`--render-backend system` ကို အသုံးပြုပါ။ ဥပမာ -

```bash
# GUI
python3 run_autonomous_vr.py --gpu nvidia -- --forklift v2 --web
```

Warehouse launcher သို့ option များကို `--` နောက်တွင် ပေးနိုင်သည်။ ဥပမာ -

```bash
# GUI
python3 run_autonomous_vr.py -- --forklift v2 --web --camera-quality compact
```

Launcher သည် ယာယီ Gazebo GUI configuration နှင့် VR profile ကို ရေးသားသောကြောင့်
မူရင်း source project များကို local ပြင်ဆင်ရန် မလိုပါ။ `build_wayland` plugin
ရှိပါက ၎င်းကို အသုံးပြုပြီး မရှိပါက `build` ကို အစားထိုးအသုံးပြုသည်။

အောက်တွင်ဖော်ပြထားသော `view_warehouse_vr.py` သည် SDF ကို စစ်ဆေးကြည့်ရှုရန်
standalone, non-ROS viewer အဖြစ် ဆက်လက်ရှိနေသည်။ ၎င်းကို autonomous launcher
နှင့် တစ်ချိန်တည်း run ပြီး လက်ရှိ simulation သို့ ချိတ်ဆက်မည်ဟု မမျှော်လင့်ပါနှင့်။

## $\color{red}{\text{စတင်အသုံးပြုခြင်း}}$

Gazebo နှင့် headset runtime ထည့်သွင်းထားသော Linux စက်တွင် standalone SDF
ကြည့်ရှုရန် -

```bash
# ROS 2 ပတ်ဝန်းကျင်ကို ဖွင့်ရန်
source /opt/ros/jazzy/setup.bash
```

```bash
# GUI
python3 view_warehouse_vr.py
```

Launcher မစတင်မီ OpenXR runtime (ဥပမာ WiVRn) ကို စတင်ပါ။ VRRobotics ကို
ကြိုတင် build လုပ်ထားရမည်။ အထက်ပါ build လုပ်နည်းကို ကြည့်ပါ။ အခြား SDF တစ်ခုကို
အောက်ပါအတိုင်း ဖွင့်နိုင်သည်။

```bash
# GUI
python3 view_warehouse_vr.py --world path/to/warehouse.sdf
```

ဤ command သည် ROS 2၊ Nav2၊ SLAM၊ RViz သို့မဟုတ် browser dashboard မပါဘဲ
warehouse နှင့် VR GUI ပါဝင်သော Gazebo simulation တစ်ခုကို စတင်ပေးသည်။
