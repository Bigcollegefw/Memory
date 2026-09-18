# NpcInfo  `fftaw3uu`

## NpcBanditDetails  `x5lu0`

ctrl: `Stype`[弓,骑,枪,盾] `first`[首次,非首次]
- Image `bgAttack`  · xy=826,43 wh=384x108
- Button `Attack`  · icon=hz0pqm7nsu1nipkfi3 · xy=975,96 wh=120x120  · ctrl: `button`[up,down] `transit`[不是中转,中转序号] `Style`[蓝色,黄色]
  - extGLoader `imgBtnUp`  · data=gearIcon=-----<autogen-end>---- · icon=hz0pqm7nsu1nipkfi2 · xy=0,0 wh=120x120 · gear=Disp:button[up],Icon:Style
  - extGLoader `imgBtnDown`  · data=gearIcon=-----<autogen-end>---- · icon=hz0pqm7nsu1nipkfi1 · xy=0,0 wh=120x120 · gear=Disp:button[down],Icon:Style
  - extGLoader `icon`  · icon=hz0pqm7nsu1nipkfi3 · xy=0,0 wh=120x120 · gear=Disp:transit[不是中转]
  - Image `n16`  · xy=3,78 wh=112x28
  - TextField `title`  · data=text=12980----<autogen-end>---- · xy=-5,74 wh=129x35
  - Label `n7`  · data=title=3792----<autogen-end>---- · title=1 · xy=35,30 wh=30x30 · gear=Disp:transit[中转序号,2]  · ctrl: `green`[数字,绿色]
    - Image `imgDi`  · xy=3,0 wh=24x30 · gear=Disp:green[数字]
    - TextField `title`  · data=text=3792----<autogen-end>---- · text=1 · xy=4,0 wh=20x26 · rel→imgDi
    - Image `imgDi2`  · xy=2,-1 wh=24x30 · gear=Disp:green[绿色]
- TextField `expend`  · text=30 · xy=1136,80 wh=110x78
- Image `bgIdentity`  · xy=485,-1 wh=349x83
- Image `bgLevel`  · xy=520,15 wh=45x45
- TextField `txtLevel`  · text=1  · xy=535,20 wh=19x39
- TextField `Name`  · text=黄巾野怪 · xy=599,18 wh=175x61
- Image `BgBandit`  · xy=-8,-8 wh=419x628
- extGLoader `Bglihui`  · icon=hz0pqm7nglk782 · xy=215,202 wh=277x398
- Image `bg2`  · xy=17,332 wh=369x66
- Image `bg3`  · xy=17,332 wh=64x66
- extGLoader `loaderIcon`  · icon=hz0pqm7nuyi9ipkfjb · xy=18,333 wh=59x63 · gear=Disp:Stype[],Icon:Stype
- TextField `txtNum`  · text=兵力 · xy=279,348 wh=52x34
- TextField `txtStype`  · text=弓兵 · xy=83,348 wh=52x34 · gear=Disp:Stype[],Text:Stype
- Image `bg4`  · xy=6,507 wh=383x96
- TextField `txtObt`  · text=可能获得 · xy=21,474 wh=93x34 · gear=Disp:first[首次,非首次]
- List `listResident`  → item: `ui://8j9fnm87xbo9ipkfg3`  · xy=20,509 wh=300x96
- Image `bgFirst`  · xy=0,611 wh=403x116 · grp=shousheng
- TextField `txtFirst`  · text=首胜奖励 · xy=141,610 wh=122x44 · grp=shousheng · gear=Disp:first[首次,非首次]
- List `listFirst`  → item: `ui://8j9fnm87xbo9ipkfg3`  · xy=51,629 wh=344x95 · grp=shousheng
- Group `shousheng`  · xy=0,610 wh=403x117 · gear=Disp:first[首次]
- List `source`  · xy=17,402 wh=367x73

---

