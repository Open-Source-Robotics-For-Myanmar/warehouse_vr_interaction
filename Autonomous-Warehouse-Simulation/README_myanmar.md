# Autonomous Warehouse Simulation ကို ဘယ်လိုအသုံးပြုမလဲ?

ဤ repository သည် ROS 2 Jazzy နှင့် Gazebo Harmonic ကိုသုံးပြီး ဂိုဒေါင်အတွင်း forklift ဖြင့် ပစ္စည်းကောက်ယူ၊ စင်ပေါ်တင်ကာ မူလနေရာသို့ပြန်မောင်းသည့် simulation project ဖြစ်သည်။ Browser dashboard နှင့် Android companion app တို့မှလည်း mission များကို ကြည့်ရှု၊ ရွေးချယ်နိုင်သည်။

## မေးလေ့ရှိသော မေးခွန်းများ

### ၁။ ဘယ်လို ကွန်ပျူတာနှင့် software လိုအပ်သလဲ?

- Ubuntu 24.04 သို့မဟုတ် WSL2
- ROS 2 Jazzy နှင့် Gazebo Harmonic
- ROS/Gazebo bridge၊ Nav2၊ SLAM Toolbox၊ RViz နှင့် Python 3
- ကင်မရာ streaming အတွက် Python Pillow
- Android app ကိုအသုံးပြုလိုပါက Android 8.0 နှင့်အထက်

ROS package များနှင့် installation အဆင့်ဆင့်ကို [warehouse setup guide](loading_dock_warehouse/README.md) တွင်ကြည့်ပါ။

### ၂။ Project ကို ဘယ်လိုဖွင့်ပြီး စတင်ရမလဲ?

Repository ကို clone လုပ်ပြီး Ubuntu/WSL terminal မှ warehouse directory သို့ဝင်ပါ။

```bash
git clone https://github.com/ROM-robotics/Autonomous-Warehouse-Simulation.git
cd Autonomous-Warehouse-Simulation/loading_dock_warehouse
source /opt/ros/jazzy/setup.bash
python3 auto_pick_and_place.py --forklift v2 --web --v2-fast-cruise --camera-quality compact
```

စတင်အသုံးပြုရန် ROS 2 Jazzy နှင့် Gazebo Harmonic ကို အရင်တပ်ဆင်ထားရပါမည်။ `source` command ကို terminal အသစ်ဖွင့်တိုင်း ပြန်လုပ်ပါ။ `python3` သို့မဟုတ် ROS package များ မတွေ့ပါက setup guide ရှိ dependency အဆင့်များကို လုပ်ဆောင်ပါ။

### ၃။ Dashboard ကို ဘယ်မှာဖွင့်ရမလဲ၊ mission ဘယ်လိုစရမလဲ?

Terminal တွင် `V2 WAREHOUSE READY` ပေါ်လာပြီးနောက် browser မှ [http://localhost:8765](http://localhost:8765) ကိုဖွင့်ပါ။ ပထမဆုံး စမ်းသပ်ရန် **Box 3 → Back row → Rack 4 → Level 1 → Slot 2** ကိုရွေးပါ။ Mission လုပ်ဆောင်နေစဉ် terminal နှင့် Gazebo ကိုဖွင့်ထားပါ။ Mission တစ်ခုမပြီးမီ နောက်တစ်ခု မစတင်ပါနှင့်။

### ၄။ `--v2-fast-cruise` နှင့် `--camera-quality compact` ဆိုတာဘာလဲ?

`--v2-fast-cruise` သည် စင်္ကြံမောင်းနှင်မှုအတွက် စမ်းသပ်ထားသော V2 အမြန်နှုန်း profile ကိုရွေးသည်။ `--camera-quality compact` သည် ကင်မရာပုံရိပ်အရည်အသွေးကို လျှော့၍ စက်ပေါ်ရှိ rendering ဝန်ကို သက်သာစေသည်။ အခြားအရည်အသွေးများ (`balanced`, `hd`) နှင့် အသုံးပြုပုံကို setup guide တွင်ဖတ်ပါ။ Gazebo real-time factor နှင့် ကွန်ပျူတာစွမ်းဆောင်ရည်အပေါ် မူတည်၍ အမှန်တကယ် လည်ပတ်နှုန်း ကွာခြားနိုင်သည်။

### ၅။ စင်ပေါ်က ပစ္စည်းပြန်ယူခြင်းကို ဘယ်လိုစမ်းသပ်ရမလဲ?

အောက်ပါ command ဖြင့် shelf retrieval စမ်းသပ်မှုကို သီးခြား Gazebo world တွင် စတင်နိုင်သည်။ `1` နေရာတွင် `1` မှ `4` အထိ shelf level ကို ရွေးပါ။ စမ်းသပ်မှုတစ်ခုပြီးတိုင်း Gazebo ကို `Ctrl+C` ဖြင့်ပိတ်ပြီးမှ နောက်တစ်ခုကို စပါ။

```bash
python3 run_forklift_v2_lift_test.py --retrieve-level 1
```

Full warehouse Store/Retrieve pilot သည် စမ်းသပ်ဆဲဖြစ်ပြီး dispatch အထိ အပြည့်အဝလုပ်ဆောင်မှုကို အတည်မပြုရသေးပါ။ ၎င်းကို စမ်းမည်ဆိုပါက အောက်ပါ optional flag ကိုသာ ထည့်ပါ။

```bash
python3 auto_pick_and_place.py --forklift v2 --web --v2-fast-cruise --retrieval --camera-quality compact
```

### ၆။ ဖုန်း သို့မဟုတ် Android app မှ ဘယ်လိုကြည့်ရမလဲ?

Ubuntu/WSL simulation နှင့် dashboard ကို အရင်ဖွင့်ပါ။ Windows တွင် PowerShell အသစ်ဖွင့်ပြီး repository ၏ `loading_dock_warehouse` directory မှ relay ကိုစတင်ပါ။

```powershell
python -m pip install Pillow
python warehouse_phone.py
```

Terminal တွင်ပြထားသော address နှင့် ယာယီ operator code ကို အသုံးပြုပါ။ ဖုန်းနှင့် Windows PC တို့သည် တူညီသော ယုံကြည်စိတ်ချရသည့် Wi-Fi network ပေါ်တွင် ရှိရပါမည်။ Android app သည် simulation အစားထိုးတစ်ခုမဟုတ်ဘဲ လည်ပတ်နေသော dashboard ကိုကြည့်ရန် companion app ဖြစ်သည်။ အသေးစိတ်ကို [Android app guide](app/README.md) တွင်ကြည့်ပါ။

### ၇။ Offline tests ကို ဘယ်လိုပြေးရမလဲ?

`loading_dock_warehouse` directory ထဲတွင် အောက်ပါ command ကိုသုံးပါ။

```bash
python3 -m unittest discover -p 'test*.py' -v
```

ဤစစ်ဆေးမှုသည် offline regression tests များဖြစ်ပြီး Gazebo ထဲတွင် လက်တွေ့ mission အောင်မြင်ကြောင်း အစားမထိုးနိုင်ပါ။

### ၈။ အသေးစိတ်လမ်းညွှန်နှင့် ကန့်သတ်ချက်များကို ဘယ်မှာဖတ်နိုင်သလဲ?

- [Warehouse setup နှင့် operation guide](loading_dock_warehouse/README.md)
- [Forklift V2 စမ်းသပ်မှုနှင့် ကန့်သတ်ချက်များ](loading_dock_warehouse/FORKLIFT_V2_PREVIEW.md)
- [Android companion app လမ်းညွှန်](app/README.md)
- [Project architecture](docs/ARCHITECTURE.md)

ဤသည် simulation project သာဖြစ်ပြီး စက်မှုလုပ်ငန်းသုံး forklift ကို ထိန်းချုပ်ရန် မဟုတ်ပါ။ V2 retrieval pilot နှင့် စင်အမြင့်များအလိုက် full warehouse mission အချို့သည် စမ်းသပ်ဆဲဖြစ်သည်။