# $\color{#00c853}{\text{Project Build နှင့် Run နည်း}}$

ဤစာရွက်သည် `romrobotics/warehouse_vr_interaction_builder:ubuntu24` image ကို
သုံးပြီး warehouse simulation ကို စမ်းသပ်ခြင်း၊ package ထုတ်ခြင်းနှင့်
run ခြင်းနည်းလမ်းများကို ဖော်ပြသည်။ Repo ကို container ထဲရှိ
`/home/mr_robot/Desktop/Git/warehouse_vr_interaction` တွင် mount လုပ်သည်။
Artifact များကို host ရှိ `build/ubuntu24/` သို့ ထုတ်သည်။

## $\color{red}{\text{Image ရှိကြောင်း စစ်ဆေးခြင်း}}$

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
docker image inspect romrobotics/warehouse_vr_interaction_builder:ubuntu24 >/dev/null && echo "image OK"
```

Image မရှိသေးပါက `.docker/01_how_to_build_docker_image.md` အတိုင်း တည်ဆောက်ပါ။

## $\color{red}{\text{Offline test နှင့် Archive build လုပ်ခြင်း}}$

`build_app_ubuntu_24.sh` သည် Python syntax စစ်ဆေးခြင်း၊ offline regression test
41 ခု ပြီးမြောက်အောင် run ခြင်းနှင့် `build/ubuntu24/` ထဲသို့ archive ထုတ်ခြင်းတို့ကို
လုပ်ဆောင်သည်။

```bash
cd ~/Desktop/Git/warehouse_vr_interaction
mkdir -p build/ubuntu24
docker run --rm \
  --user "$(id -u):$(id -g)" \
  -e HOME=/home/mr_robot \
  -v "$PWD:/home/mr_robot/Desktop/Git/warehouse_vr_interaction" \
  -v "$PWD/.docker/dl:/home/mr_robot/Desktop/Git/warehouse_vr_interaction/.docker/dl:ro" \
  -w /home/mr_robot/Desktop/Git/warehouse_vr_interaction \
  --entrypoint /bin/bash \
  romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  -lc 'bash .docker/build_app_ubuntu_24.sh'
```

ရလဒ်:

```text
build/ubuntu24/warehouse_vr_interaction-ubuntu24.tar.gz
```

## $\color{red}{\text{Offline Test သီးသန့် Run ခြင်း}}$

```bash
# CLI test
cd ~/Desktop/Git/warehouse_vr_interaction
docker run --rm \
  --user "$(id -u):$(id -g)" \
  -v "$PWD:/home/mr_robot/Desktop/Git/warehouse_vr_interaction" \
  -w /home/mr_robot/Desktop/Git/warehouse_vr_interaction/Autonomous-Warehouse-Simulation/loading_dock_warehouse \
  --entrypoint /bin/bash \
  romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  -lc 'export PYTHONPATH="" && source /opt/ros/jazzy/setup.bash && export PYTHONDONTWRITEBYTECODE=1 && python3 -m unittest discover -p "test*.py" -v'
```

## $\color{red}{\text{GUI ဖြင့် Simulation Run ခြင်း}}$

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
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v "$PWD:/home/mr_robot/Desktop/Git/warehouse_vr_interaction" \
  -w /home/mr_robot/Desktop/Git/warehouse_vr_interaction/Autonomous-Warehouse-Simulation/loading_dock_warehouse \
  --entrypoint /bin/bash \
  romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  -lc 'export PYTHONPATH="" && source /opt/ros/jazzy/setup.bash && python3 auto_pick_and_place.py --forklift v2 --web --v2-fast-cruise --camera-quality compact'
```

Browser dashboard ကို `http://localhost:8765` တွင် ဖွင့်ပါ။ GPU မရှိပါက
`auto_pick_and_place.py` နောက်တွင် `--render-backend software` ထည့်ပါ။
CPU software rendering ဖြင့် launcher ကို run လိုပါက:

```bash
# CLI
cd ~/Desktop/Git/warehouse_vr_interaction
docker run --rm -it \
  --network host \
  --user "$(id -u):$(id -g)" \
  -e DISPLAY="$DISPLAY" \
  -e XAUTHORITY="${XAUTHORITY:-$HOME/.Xauthority}" \
  -e HOME=/home/mr_robot \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v "$PWD:/home/mr_robot/Desktop/Git/warehouse_vr_interaction" \
  -w /home/mr_robot/Desktop/Git/warehouse_vr_interaction \
  --entrypoint /bin/bash \
  romrobotics/warehouse_vr_interaction_builder:ubuntu24 \
  -lc 'export PYTHONPATH="" && source /opt/ros/jazzy/setup.bash && python3 run_autonomous.py --gpu cpu'
```

## $\color{red}{\text{Artifact Directory များ}}$

- `.docker/dl/` — build အတွက် ကြိုယူထားသော artifact များ ထားရန်။ လက်ရှိတွင်
  ပြင်ပ artifact မလိုအပ်သဖြင့် အလွတ်ထားသည်။
- `build/ubuntu24/` — build script ထုတ်သော archive နှင့် ရလဒ်များ ထားရန်။

## $\color{red}{\text{မှတ်ချက်များ}}$

- Container ထဲတွင် `source /opt/ros/jazzy/setup.bash` ကို အမြဲ run ပါ။
- Python conflict မဖြစ်ရန် `export PYTHONPATH=""` ကို `source /opt/ros/jazzy/setup.bash` မတိုင်မီ အသုံးပြုပါ။
- GUI container အတွက် X11 display လိုအပ်သည်။ Headless server တွင်
  `--render-backend software` နှင့် offscreen test ကိုသာ အသုံးပြုပါ။
- Base image ကို `docker pull` မလုပ်ဘဲ local တွင် ရှိထားရမည်။
