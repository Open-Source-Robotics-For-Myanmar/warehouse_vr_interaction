# $\color{#00c853}{\text{Docker Image တည်ဆောက်နည်း}}$

ဤစာရွက်သည် `romrobotics/warehouse_vr_interaction_builder:ubuntu24` image ကို
`romrobotics/jazzy_desktop:base` ပေါ်မှ တည်ဆောက်ပုံကို ဖော်ပြသည်။ Image ထဲတွင်
ROS 2 Jazzy desktop၊ Gazebo Harmonic၊ Nav2၊ SLAM Toolbox၊ `ros_gz_bridge`၊
Pillow နှင့် PyYAML တို့ ပါဝင်သည်။ Project source ကို image ထဲ မကူးဘဲ
`docker run` အချိန်တွင် repo ကို mount လုပ်အသုံးပြုသည်။

## $\color{red}{\text{လိုအပ်သော ဖိုင်များနှင့် directory များ}}$

| ဖိုင် သို့မဟုတ် directory | ရည်ရွယ်ချက် |
| --- | --- |
| `.docker/Dockerfile` | `romrobotics/jazzy_desktop:base` ပေါ်မှ image recipe |
| `.docker/build_image_ubuntu_24.sh` | Host ဘက်က image build script |
| `.docker/build_app_ubuntu_24.sh` | Container ထဲမှ test နှင့် package လုပ်သော script |
| `.docker/dl/` | ကြိုယူထားသော artifact များအတွက် directory |
| `.docker/.dockerignore` | Build context ထဲက မလိုအပ်သော ဖိုင်များ ဖယ်ရန် |
| `dependencies.yaml` | Software နှင့် package version မှတ်တမ်း |
| `build-matrix.yaml` | Build target မှတ်တမ်း |

## $\color{red}{\text{ကြိုတင်လိုအပ်ချက်များ}}$

- Docker Engine သို့မဟုတ် Docker Desktop ရှိရမည်။
- `romrobotics/jazzy_desktop:base` image ကို local တွင် ရှိထားရမည်။
- Build script သည် `docker pull` မလုပ်ပါ။ Base image မရှိပါက error ပြပြီး ရပ်သည်။
- ROS package များ install လုပ်ရန် network လိုအပ်သည်။
- Ubuntu 24.04 / x86_64 host ကို အသုံးပြုပါ။

## $\color{red}{\text{အမြန်တည်ဆောက်နည်း}}$

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
chmod +x .docker/build_image_ubuntu_24.sh
./.docker/build_image_ubuntu_24.sh
```

ထွက်လာသော image အမည်မှာ `romrobotics/warehouse_vr_interaction_builder:ubuntu24`
ဖြစ်သည်။ Cache မသုံးဘဲ အသစ်ဆောက်လိုပါက:

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
./.docker/build_image_ubuntu_24.sh --no-cache --progress=plain
```

## $\color{red}{\text{ကိုယ်တိုင် docker build လုပ်နည်း}}$

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
docker build \
  --file .docker/Dockerfile \
  --build-arg USER_UID=1000 \
  --build-arg USER_GID=1000 \
  --tag romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  .docker
```

## $\color{red}{\text{စစ်ဆေးခြင်း}}$

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
docker run --rm romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  bash -lc 'id; source /opt/ros/jazzy/setup.bash; ros2 pkg prefix nav2_planner; ros2 pkg prefix slam_toolbox; ros2 pkg prefix ros_gz_bridge; python3 -c "import PIL, yaml"'
```

စစ်ဆေးရမည့်အချက်များ:

- User မှာ uid `1000` ဖြစ်သော `mr_robot` ဖြစ်ရမည်။
- `/home/mr_robot/Desktop/Git/warehouse_vr_interaction` directory ရှိရမည်။
- `nav2_planner`, `slam_toolbox`, `ros_gz_bridge` package များ ရှိရမည်။
- `PIL` နှင့် `yaml` module များ import လုပ်နိုင်ရမည်။

## $\color{red}{\text{ဖြစ်တတ်သော ပြဿနာများ}}$

- Base image မရှိဟု error ပြပါက image ကို local registry သို့မဟုတ် archive မှ
  ထည့်ပြီးမှ build လုပ်ပါ။ Script သည် pull မလုပ်ပါ။
- ROS apt source မရှိပါက Dockerfile က `packages.ros.org` source ကို အလိုအလျောက်
  ထည့်ပေးသည်။ Network proxy ရှိပါက Docker daemon တွင် proxy သတ်မှတ်ပါ။
- GUI မလိုဘဲ စမ်းသပ်ရန် `.docker/02_how_to_build_app.md` ထဲက offscreen method ကို
  အသုံးပြုပါ။
