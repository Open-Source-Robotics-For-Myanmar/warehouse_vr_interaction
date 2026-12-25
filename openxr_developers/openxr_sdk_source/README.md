# $\color{#00c853}{\text{OpenXR SDK အရင်းအမြစ်ပရောဂျက်}}$

<!--
Copyright (c) 2017-2024, The Khronos Group Inc.

SPDX-License-Identifier: CC-BY-4.0
-->

> ဤဖိုင်သည် မူရင်း OpenXR SDK Sources README ကို မြန်မာဘာသာသို့ ဘာသာပြန်ထားခြင်းဖြစ်သည်။

ဤ repository တွင် OpenXR loader၊ validation layer များနှင့် code sample များ
အတွက် implementation များ၏ source code နှင့် build script များ ပါဝင်သည်။

တရားဝင် public repository ကို
<https://github.com/KhronosGroup/OpenXR-SDK-Source/> တွင် ရရှိနိုင်သည်။
ထိုနေရာတွင် အများပြည်သူကြည့်ရှုနိုင်သော Issue tracker ရှိပြီး၊
အများပြည်သူထံမှ patch များ (Pull Request များ) ကို လက်ခံသည်။

OpenXR (header နှင့် loader) ကို အသုံးပြုပြီး dependency အနည်းဆုံးဖြင့်
application ရေးသားလိုပါက <https://github.com/KhronosGroup/OpenXR-SDK/> ကို
ကြည့်ပါ။ ထို project သည် ဤ project ကို အခြေခံထားသော်လည်း generated file
အားလုံးကို ကြိုတင်ထည့်သွင်းထားသောကြောင့် Python သို့မဟုတ် build အချိန်တွင်
file generate လုပ်ရန် မလိုအပ်ပါ။ ထို့အပြင် application တစ်ခု၏ အစိတ်အပိုင်း
အဖြစ် ပုံမှန်အားဖြင့် build မလုပ်သော sample၊ test နှင့် API layer များကို
မပါဝင်စေထားပါ။

## $\color{red}{\text{Directory ဖွဲ့စည်းပုံ}}$
<!-- REUSE-IgnoreStart -->
- `BUILDING.md` - project များ build လုပ်ရန် ညွှန်ကြားချက်များ
- `README.md` - ဤဖိုင်
- `COPYING.md` - မူပိုင်ခွင့်နှင့် လိုင်စင်ဆိုင်ရာ အချက်အလက်များ
- `CODE_OF_CONDUCT.md` - လိုက်နာကျင့်ဝတ်
- `external/` - repository ရှိ project များအတွက် ပြင်ပ code
- `include/` - OpenXR platform include file
- `specification/` - `xr.xml` file
- `src/` - project အမျိုးမျိုးအတွက် source code
- `src/api_layer` - API layer များဖန်တီးရန် sample code
- `src/loader` - OpenXR loader code
- `src/tests` - test code အမျိုးမျိုး (sample code ကိုရှာလိုပါက `hello_xr/` မှ စတင်ပါ)
<!-- REUSE-IgnoreEnd -->

လက်ရှိတွင် အကောင်းဆုံး sample code များကို
[src/tests/hello_xr/](src/tests/hello_xr) တွင် တွေ့နိုင်သည်။
နောင်တွင် ထပ်မံထည့်သွင်းသွားမည်။

## $\color{red}{\text{Build လုပ်ခြင်း}}$

[BUILDING.md](BUILDING.md) ကို ကြည့်ပါ။

## $\color{red}{\text{Git blame နှင့်ပတ်သက်သော မှတ်ချက်}}$

`git blame` ရလဒ်ကို ပိုမိုရှင်းလင်းစေရန် "bulk commit" များကို
`.git-blame-ignore-revs` file တွင် မှတ်တမ်းတင်ထားသည်။ ဝမ်းနည်းစရာမှာ web
interface များက ဤ file ကို လက်ရှိအချိန်ထိ ကိုင်တွယ်နိုင်ခြင်းမရှိသေးသော်လည်း
command line မှ အသုံးပြုနိုင်သည်။ အသေးစိတ်အတွက်
[--ignore-revs-file docs](https://git-scm.com/docs/git-blame#Documentation/git-blame.txt---ignore-revs-fileltfilegt)
နှင့် အသုံးပြုပုံဆိုင်ရာ အချက်အလက်များအတွက်
[ignore-revs အကြောင်း blog post](https://www.moxio.com/blog/43/ignoring-bulk-change-commits-with-git-blame)
ကို ကြည့်ပါ။
