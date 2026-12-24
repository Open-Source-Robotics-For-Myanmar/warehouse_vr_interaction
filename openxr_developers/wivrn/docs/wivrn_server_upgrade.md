# $\color{#00c853}{\text{WiVRn Server 26.11 အဆင့်မြှင့်ခြင်းနှင့် Build လိုအပ်ချက်}}$

Headset ဘက်ရှိ WiVRn client version (`26.11`) နှင့် PC ဘက်ရှိ WiVRn server version (`26.9`) မတူညီပါက protocol incompatible အမှားပြပြီး ချိတ်ဆက်၍မရပါ။ [wivrn/README.md](../../wivrn/README.md) အရ PC server နှင့် headset client သည် WiVRn version တူညီရမည်။

သက်ဆိုင်ရာဖိုင်များ: [wivrn/docs/building.md](../../wivrn/docs/building.md)၊ [wivrn/CMakeLists.txt](../../wivrn/CMakeLists.txt)၊ [openxr_sdk_source/BUILDING.md](../../openxr_sdk_source/BUILDING.md)၊ [00_openxr_setup.md](./00_openxr_setup.md)

## $\color{red}{\text{Q1. building.md အတိုင်း Source မှ Build လုပ်ရန် လိုပါသလား}}$

**Source မှ build လုပ်ရန် မလိုပါ။** အကြောင်းရင်းများမှာ အောက်ပါအတိုင်းဖြစ်သည်—

1. **Flathub တွင် `26.11` ရရှိနိုင်ပြီးဖြစ်ခြင်း** — လက်ရှိစက်တွင် WiVRn ကို Flatpak (`io.github.wivrn.wivrn`, `system` installation) ဖြင့် သွင်းထားပြီး Flathub `stable` branch ၌ **Version `26.11`** အသင့်ရှိနေပြီဖြစ်သည်။ `flatpak update` လုပ်ရုံဖြင့် `26.9` မှ `26.11` သို့ တိုက်ရိုက် အဆင့်မြှင့်နိုင်သည်။
2. **Ubuntu 22.04 တွင် Native Build Dependency ကွာဟချက်ရှိခြင်း** — [wivrn/docs/building.md](../../wivrn/docs/building.md) နှင့် [wivrn/CMakeLists.txt](../../wivrn/CMakeLists.txt) သည် အောက်ပါ version အသစ်များကို တောင်းဆိုထားပြီး လက်ရှိ Ubuntu 22.04.5 LTS default package များထက် မြင့်နေသည်—

| လိုအပ်ချက် | `wivrn` (`v26.11`) လိုအပ်သော Version | လက်ရှိ Ubuntu 22.04 စက်ရှိ Version |
|---|---|---|
| CMake | `>= 3.28` | `3.22.1` |
| C++ Standard | `C++23` | `g++ 11.4.0` |
| Vulkan Headers (`libvulkan-dev`) | `>= 1.4.304` | `1.3.204` |
| Boost (`locale`, `url`, `iostreams`) | `>= 1.75.0` (`Boost.URL` ပါရမည်) | `1.74.0` |
| Dashboard GUI | `Qt6` နှင့် `Kirigami (KF6)` | Ubuntu 22.04 တွင် default မပါပါ |

3. **`openxr_sdk_source/BUILDING.md` ကိုလည်း ထပ် build ရန် မလိုခြင်း** — [openxr_sdk_source/BUILDING.md](../../openxr_sdk_source/BUILDING.md) သည် Khronos OpenXR Loader နှင့် `hello_xr` စမ်းသပ် tool အတွက်သာ ဖြစ်ပြီး WiVRn server မဟုတ်ပါ။ စက်တွင် `libopenxr-dev` နှင့် `openxr_sdk_source/build/linux_debug` ရှိပြီးသားဖြစ်သည်။

WiVRn source code ကို ကိုယ်တိုင် ပြင်ဆင်ရေးသားခြင်း မပြုသရွေ့ အောက်ပါ Flatpak update နည်းလမ်းကိုသာ အသုံးပြုပါ။

## $\color{red}{\text{Q2. PC Server ကို WiVRn 26.9 မှ 26.11 သို့ ဘယ်လို အဆင့်မြှင့်မလဲ}}$

### $\color{cyan}{\text{၁။ Flathub မှ တိုက်ရိုက် Update လုပ်ခြင်း}}$

လက်ရှိပွင့်နေသော WiVRn server/dashboard ကို အရင်ပိတ်ပြီး Flathub မှ `26.11` သို့ update လုပ်ပါ (KDE runtime `org.kde.Platform/x86_64/6.11` ကိုပါ အလိုအလျောက် ဆွဲသွင်းပေးမည်)။

```bash
# CLI
flatpak kill io.github.wivrn.wivrn 2>/dev/null || true
flatpak remote-info flathub io.github.wivrn.wivrn
flatpak update io.github.wivrn.wivrn -y
flatpak update -y
flatpak list --app | grep -i wivrn
```

Output တွင် `io.github.wivrn.wivrn` ၏ version သည် `26.11` ဖြစ်နေရမည်။

### $\color{cyan}{\text{၂။ GitHub Release Flatpak Bundle ဖြင့် သွင်းခြင်း}}$

Flathub mirror နောက်ကျနေပါက GitHub release `v26.11` ရှိ `wivrn-server.flatpak` ကို တိုက်ရိုက် download လုပ်၍ သွင်းနိုင်သည်။

```bash
# CLI
gh release download v26.11 -R WiVRn/WiVRn -p "wivrn-server.flatpak"
flatpak install --system ./wivrn-server.flatpak -y
rm -f ./wivrn-server.flatpak
flatpak list --app | grep -i wivrn
```

### $\color{cyan}{\text{၃။ OpenXR Runtime Symlink စစ်ဆေးခြင်း}}$

`$HOME/.config/openxr/1/active_runtime.json` သည် Flatpak ၏ `active` directory သို့ symlink ချိတ်ထားပါက update ပြီးနောက် `26.11` library အသစ်ဆီသို့ အလိုအလျောက် ညွှန်းပေးသည်။ သေချာစေရန် အောက်ပါအတိုင်း စစ်ဆေးပါ။

```bash
# CLI
mkdir -p "$HOME/.config/openxr/1"
WIVRN_APP_DIR="$(dirname "$(flatpak info --show-location io.github.wivrn.wivrn)")/active/files"
ln -sfn \
  "$WIVRN_APP_DIR/share/openxr/1/openxr_wivrn.json" \
  "$HOME/.config/openxr/1/active_runtime.json"

XR_MANIFEST="$(readlink -f "$HOME/.config/openxr/1/active_runtime.json")"
XR_LIB="$(dirname "$XR_MANIFEST")/../../../lib/wivrn/libopenxr_wivrn.so"
echo "$XR_MANIFEST"
realpath "$XR_LIB"
test -f "$XR_LIB"
ldd "$XR_LIB" | grep "not found" || true
```

### $\color{cyan}{\text{၄။ Avahi နှင့် Firewall Port များ စစ်ဆေးခြင်း}}$

Headset မှ PC server ကို Wi-Fi ပေါ်တွင် ရှာတွေ့ပြီး ချိတ်ဆက်နိုင်ရန် `avahi-daemon` အလုပ်လုပ်နေရမည်ဖြစ်ပြီး firewall ဖွင့်ထားပါက port `5353/udp` နှင့် `9757/tcp,udp` ဖွင့်ထားရမည်။

```bash
# CLI
sudo systemctl enable --now avahi-daemon
systemctl status avahi-daemon --no-pager
```

UFW firewall အသုံးပြုထားပါကသာ အောက်ပါ command ကို run ပါ။

```bash
# CLI
sudo ufw allow 5353/udp
sudo ufw allow 9757
```

### $\color{cyan}{\text{၅။ WiVRn Dashboard ဖွင့်ပြီး Headset ချိတ်ဆက်ခြင်း}}$

PC ဘက်တွင် WiVRn dashboard ကိုဖွင့်ပြီး Headset (`26.11`) မှ Connect နှိပ်ပါ။

```bash
# GUI
flatpak run io.github.wivrn.wivrn
```

USB ကြိုးဖြင့် ADB မှတစ်ဆင့် တိုက်ရိုက်ချိတ်ဆက်လိုပါက အောက်ပါအတိုင်း run နိုင်သည်။

```bash
# CLI
adb devices -l
adb reverse tcp:9757 tcp:9757
adb shell am start \
  -a android.intent.action.VIEW \
  -d "wivrn+tcp://localhost" \
  org.meumeu.wivrn
```

## $\color{red}{\text{Q3. Source မှ ကိုယ်တိုင် Build လုပ်လိုပါက ဘာတွေလိုအပ်သလဲ}}$

`wivrn` code ကို ပြင်ဆင်စမ်းသပ်ရန် [wivrn/docs/building.md](../../wivrn/docs/building.md) အတိုင်း native build လုပ်လိုမှသာ အောက်ပါပတ်ဝန်းကျင် လိုအပ်သည် (CI တွင် [wivrn/.github/workflows/Build.yml](../../wivrn/.github/workflows/Build.yml) အရ `ubuntu-26.04` သုံးထားသည်)—

- Build tools: `cmake >= 3.28`၊ `ninja-build`၊ `pkg-config`၊ `glslang-tools`၊ `spirv-tools`၊ C++23 compiler
- Server libraries: `libvulkan-dev (>= 1.4.304)`၊ `libboost-all-dev (>= 1.75, url/locale/iostreams)`၊ `libssl-dev`၊ `libavcodec-dev`၊ `libavutil-dev`၊ `libx264-dev`၊ `libdrm-dev`၊ `libavahi-client-dev`၊ `libavahi-glib-dev`၊ `libeigen3-dev`၊ `nlohmann-json3-dev`၊ `libcli11-dev`၊ `libpipewire-0.3-dev`၊ `libsystemd-dev`၊ `librsvg2-dev`၊ `libnotify-dev`၊ `libarchive-dev`၊ `libudev-dev`၊ `libglib2.0-dev-bin`
- Dashboard libraries (optional): `Qt6`၊ `extra-cmake-modules`၊ `KF6Kirigami`၊ `KF6CoreAddons`၊ `KF6IconThemes`၊ `KF6QQC2DesktopStyle`၊ `qcoro-qt6-dev`

Dependency ပြည့်စုံသော စက်ပေါ်တွင် server သီးသန့် build ရန်—

```bash
# CLI
cd ~/Desktop/Git/openxr_developers/wivrn
cmake -B build-server . -GNinja -DWIVRN_BUILD_CLIENT=OFF -DCMAKE_BUILD_TYPE=RelWithDebInfo
cmake --build build-server
```

Server နှင့် Dashboard နှစ်ခုလုံး build ရန်—

```bash
# CLI
cd ~/Desktop/Git/openxr_developers/wivrn
cmake -B build-dashboard . -GNinja \
  -DWIVRN_BUILD_CLIENT=OFF \
  -DWIVRN_BUILD_SERVER=ON \
  -DWIVRN_BUILD_DASHBOARD=ON \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo
cmake --build build-dashboard
```

## $\color{red}{\text{NVIDIA GPU NVENC မှတ်ချက်}}$

ဤစက်တွင် NVIDIA GeForce RTX 3060 သုံးထားသဖြင့် NVENC hardware encoder အလုပ်လုပ်ချိန် CUDA ကြောင့် GPU P2 state တွင် ကန့်သတ်ခံရပါက [wivrn/docs/nvenc.md](../../wivrn/docs/nvenc.md) ပါ `$HOME/.nv/nvidia-application-profiles-rc` profile ကို ထည့်သွင်းနိုင်သည်။ GPU သည် P0 state သို့ ပုံမှန်ရောက်ရှိနေပါက ပြောင်းလဲရန် မလိုပါ။
