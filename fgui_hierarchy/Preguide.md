# Preguide  `4oy3xnr3`

## Assets

- **Atlas**: ``
- **Image**: `1014`, `bg_diban`, `bg_diban1`, `bg_guang`, `bg_jz2`, `bg_jz4`, `bg_kuang`, `bg_kuang1`, `bg_mubiaodi00`, `bg_playername`, `bg_playername_00`, `bg_talk_xs`, `bg_xinshou_jiantou1`, `bg_xinshou_jiantou2`, `bg_xinshou_jiantou3`, `bg_xinshouyin`, `bg_xinshouyin2`, `bg_zj`, `btn_playername`, `btn_rule_close01`, `btn_upgrade`, `icon_dialogbox_jantou`, `icon_jingshi`, `icon_shou`, `icon_tx`, `img_newguide_hint_02`, `img_newguide_hint_03`, `img_newguide_hint_04`, `img_newguide_hint_05`, `img_newguide_hint_06`, `img_newguide_lightround`, `img_xinshou`, `img_xinshou2`

---

## Btn_Specialname_Close  `nidrlm89op`

ctrl: `button`[up,down]
trans: `t0`
- Image `n3`  · xy=0,0 wh=68x298 · gear=Color:button

---

## BubbleFrame  `m0w1lm89p3`

ctrl: `Photo`[隐藏,显示] `PhotoType`[游戏内武将,程普] `NewGuide`[游戏内低模,带头像的部曲]
- Image `n33`  · xy=49,-44 wh=9x15 · grp=n36 · gear=Disp:Photo[隐藏]
- Image `n32`  · xy=12,-189 wh=408x153 · grp=n36 · rel→txtInfo
- Image `n34`  · xy=-43,-39 wh=15x10 · grp=groupPhoto
- Image `Bg`  · xy=-83,-135 wh=98x98 · grp=groupPhoto
- Component `imgMask`  · xy=-78,-131 wh=91x91 · grp=groupPhoto  · ctrl: `PhotoType`[游戏内武将,程普]
  - extGLoader `icon`  · data=gearIcon=1-ui://4oy3xnr3sfkilm89oh----<autogen-end>---- · icon=hz0pqm7nuszo7j · xy=0,0 wh=125x125 · gear=Icon:PhotoType · rel→imgMask
  - Graph `imgMask`  · xy=0,0 wh=91x91 · rel→imgMask
- Image `n29`  · xy=-82,-134 wh=96x96 · grp=groupPhoto
- Group `groupPhoto`  · xy=-83,-135 wh=98x106 · grp=groupPhotoRoot · gear=Disp:Photo[显示]
- Group `groupPhotoRoot`  · xy=-83,-135 wh=98x106 · grp=n36
- TextField `txtInfo`  · xy=217,-52 wh=388x92 · grp=n36 · gear=Size:Photo
- Group `n36`  · xy=-83,-135 wh=481x106 · gear=XY:NewGuide

---

## BubbleFrame2  `u8j8lm89q2`

ctrl: `Direction`[右,左]
- Image `imgFrame1`  · xy=9,-30 wh=372x46 · grp=groupRight · rel→txtInfo1
- Image `imgArrow1`  · xy=0,-8 wh=9x15 · grp=groupRight · rel→imgFrame1
- RichTextField `txtInfo1`  · xy=18,-25 wh=355x36 · grp=groupRight · rel→imgFrame1
- Group `groupRight`  · xy=0,-30 wh=381x46 · gear=Disp:Direction[右]
- Image `imgFrame2`  · xy=-381,-30 wh=372x48 · grp=groupLeft · rel→txtInfo2
- Image `imgArrow2`  · xy=-9,-8 wh=9x15 · grp=groupLeft · rel→imgFrame2
- RichTextField `txtInfo2`  · xy=-372,-25 wh=355x36 · grp=groupLeft · rel→imgFrame2
- Group `groupLeft`  · xy=-381,-30 wh=381x48 · gear=Disp:Direction[左]

---

## BubbleWorker  `9vkclm89px`

- Image `imgFrame`  · xy=9,-23 wh=68x46 · grp=n3 · rel→txtInfo
- TextField `txtInfo`  · xy=22,-18 wh=41x36 · grp=n3
- Image `imgArrow`  · xy=0,-7 wh=9x15 · grp=n3
- Graph `touch`  · xy=43,0 wh=98x80 · grp=n3 · rel→txtInfo
- Group `n3`  · xy=-6,-40 wh=98x80

---

## Button1  `kcfoh`

ctrl: `button`[up,down,over,selectedOver]
- Image `n2`  · xy=9,2 wh=68x98 · gear=Disp:button[up] · rel→
- Image `n4`  · xy=9,2 wh=68x98 · gear=Disp:button[down,over] · rel→

---

## ButtonExpend  `euc4lm89pw`

ctrl: `button`[up,down,disable]
- Image `btn2`  · xy=0,0 wh=238x68 · gear=Disp:button[disable]
- Image `btn1`  · xy=0,0 wh=270x68 · gear=Disp:button[up,down] · rel→
- Image `bgNum`  · xy=49,22 wh=70x24 · rel→num
- extGLoader `icon`  · icon=hz0pqm7nmono3b · xy=28,13 wh=40x40 · rel→
- TextField `num`  · data=text=5590----<autogen-end>---- · xy=64,13 wh=47x42
- TextField `title`  · data=text=1028----<autogen-end>---- · xy=138,13 wh=64x42 · rel→

---

## ButtonGuide  `10jt1r`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · data=src=ui/activity/btn_yin.png----<autogen-end>---- · xy=0,0 wh=82x82

---

## ButtonTowerUpgrade  `h1mrlm89pd`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=100x100 · rel→
- TextField `title`  · data=text=1077----<autogen-end>---- · xy=22,67 wh=56x36 · rel→

---

## Componenthero  `vbu7lm89q1`

ctrl: `PhotoType`[游戏内武将,程普]
- extGLoader `icon`  · data=gearIcon=1-ui://4oy3xnr3sfkilm89oh----<autogen-end>---- · icon=hz0pqm7nuszo7j · xy=0,0 wh=146x146 · gear=Icon:PhotoType · rel→
- Graph `imgMask`  · xy=0,0 wh=112x112 · rel→

---

## ComPressTower  `f6fhlm89q4`

trans: `out`
- Image `imgBg`  · xy=-160,-120 wh=1600x960 · rel→
- Graph `graphSun`  · xy=0,-30 wh=1280x720 · rel→
- Graph `graphBottom`  · xy=639,358 wh=1280x720 · rel→
- Graph `graphSmog`  · xy=651,971 wh=1280x720 · rel→
- Graph `graphTxt`  · xy=465,465 wh=0x0 · rel→

---

## ComSkip  `e4rllm89qm`

- Button `btnSkip`  · xy=1132,19 wh=100x42 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n5`  · data=src=ui/cgdialogue/btn_skip.png----<autogen-end>---- · xy=0,0 wh=98x42

---

## ComTowerDialog  `a11xlm89pg`

- Image `imgFrame`  · xy=0,0 wh=268x61 · rel→txtInfo
- TextField `txtInfo`  · xy=15,14 wh=238x32
- Image `n2`  · xy=-97,-21 wh=95x89

---

## ComWarning  `8v5ylm89oz`

- Image `n0`  · xy=0,0 wh=104x104
- Graph `eff`  · xy=52,51 wh=0x0

---

## Cursor  `oy1xj`

ctrl: `FloatBoxLocation`[None,RightTop,Right,RightLower,LeftLower,Left,LeftTop,Top,Lower]
- Component `FloatBox`  · xy=100,-40 wh=197x39 · gear=Disp:FloatBoxLocation[RightTop,Right,RightLower,LeftLower,Left,LeftTop,Top,Lower],XY:FloatBoxLocation
  - Image `BottomFrame`  · xy=-1,0 wh=215x41
  - TextField `txt`  · data=text=12939----<autogen-end>---- · xy=42,6 wh=168x29
  - Image `n8`  · xy=-33,-22 wh=95x89 · rel→BottomFrame
- Component `Eff`  · xy=40,40 wh=80x80
  - Image `Pointer`  · xy=40,-12 wh=71x75
  - Image `n5`  · xy=38,40 wh=500x500
  - Image `n6`  · xy=38,40 wh=500x500
  - Image `n7`  · xy=38,40 wh=500x500
  - Image `n8`  · xy=38,40 wh=500x500
  - Image `n9`  · xy=38,40 wh=500x500
  - Image `n10`  · xy=38,40 wh=500x500

---

## CursorEffect  `oq8b22`

trans: `in`
- Image `Pointer`  · xy=40,-12 wh=71x75
- Image `n5`  · xy=38,40 wh=500x500
- Image `n6`  · xy=38,40 wh=500x500
- Image `n7`  · xy=38,40 wh=500x500
- Image `n8`  · xy=38,40 wh=500x500
- Image `n9`  · xy=38,40 wh=500x500
- Image `n10`  · xy=38,40 wh=500x500

---

## CursorLine  `r1sj3c`

ctrl: `FloatBoxLocation`[None,RightTop,Right,RightLower,LeftLower,Left,LeftTop,Top,Lower]
- Component `FloatBox`  · xy=100,-40 wh=220x43 · gear=Disp:FloatBoxLocation[RightTop,Right,RightLower,LeftLower,Left,LeftTop,Top,Lower],XY:FloatBoxLocation
  - Image `imgFrame`  · xy=0,-5 wh=435x45 · rel→txtInfo
  - RichTextField `txtInfo`  · data=text=11219----<autogen-end>---- · xy=7,2 wh=417x29
- Component `Eff`  · xy=40,40 wh=80x80
  - Image `Pointer`  · xy=40,-12 wh=71x75
  - Image `n5`  · xy=38,40 wh=500x500
  - Image `n6`  · xy=38,40 wh=500x500
  - Image `n7`  · xy=38,40 wh=500x500
  - Image `n8`  · xy=38,40 wh=500x500
  - Image `n9`  · xy=38,40 wh=500x500
  - Image `n10`  · xy=38,40 wh=500x500

---

## Finger  `oy1xm`

- Image `n0`  · xy=0,0 wh=134x134

---

## FloatBox  `oy1xn`

- Image `BottomFrame`  · xy=-1,0 wh=215x41
- TextField `txt`  · data=text=12939----<autogen-end>---- · xy=42,6 wh=168x29
- Image `n8`  · xy=-33,-22 wh=95x89 · rel→BottomFrame

---

## Line  `oy1xl`

trans: `in`
- Image `Arrowheads`  · xy=23,45 wh=28x354 · rel→
- Image `n13`  · xy=-3,0 wh=52x46 · rel→
- Image `n14`  · xy=-3,354 wh=52x46 · rel→

---

## Line1  `oy1xk`

trans: `in`
- Image `Arrowheads1`  · xy=15,20 wh=28x483 · rel→
- Image `BigArrowheads1`  · xy=3,-26 wh=52x46 · rel→
- Image `BigArrowheads2`  · xy=3,498 wh=52x46 · rel→

---

## PlayerName  `wvas0`

ctrl: `guide`[新手,普通,免费,隐藏] `sex`[男,女,无] `arae`[大陆,台服,韩国,东南亚]
- Image `n34`  · xy=-380,-210 wh=1560x720
- Image `imgBottomFrame`  · data=src=ui/preguide/bg_playername.png----<autogen-end>---- · xy=306,319 wh=614x638 · rel→
- TextField `n32`  · data=text=12938----<autogen-end>---- · xy=-74,88 wh=33x101
- Component `imgRoles`  · xy=69,10 wh=184x294 · grp=n35  · ctrl: `Grade`[白色,绿色,蓝色,紫色,橙色] `Busy`[正常,忙碌中] `Star`[0星,1星,2星,3星,4星,5星,6星]
  - Image `n39`  · xy=0,0 wh=187x294 · rel→imgRoles
  - extGLoader `Hero_pic`  · icon=hz0pqm7nglk782 · xy=0,0 wh=184x294 · rel→imgRoles
- Button `btnConfirmed`  · data=title=1028----<autogen-end>---- · title=确定 · xy=243,440 wh=220x68 · grp=n35 · gear=Disp:guide[新手]  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=220x68 · gear=Disp:Button[disable] · rel→btnConfirmed
  - Image `btn_yellow_00`  · xy=0,0 wh=220x68 · gear=Disp:Button[up,down] · rel→btnConfirmed
  - TextField `title`  · text=确定 · xy=110,34 wh=190x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=207,12 wh=0x0 · rel→btnConfirmed
- Button `btnConfirmed2`  · icon=hz0pqm7nmono3b · xy=243,440 wh=220x68 · grp=n35 · gear=Disp:guide[普通]  · ctrl: `button`[up,down,disable]
  - Image `btn2`  · xy=0,0 wh=238x68 · gear=Disp:button[disable]
  - Image `btn1`  · xy=0,0 wh=220x68 · gear=Disp:button[up,down] · rel→btnConfirmed2
  - Image `bgNum`  · xy=49,22 wh=70x24 · rel→num
  - extGLoader `icon`  · icon=hz0pqm7nmono3b · xy=28,13 wh=0x40 · rel→btnConfirmed2
  - TextField `num`  · data=text=5590----<autogen-end>---- · xy=64,13 wh=47x42
  - TextField `title`  · data=text=1028----<autogen-end>---- · xy=138,13 wh=14x42 · rel→btnConfirmed2
- Button `btnFree`  · data=title=12834----<autogen-end>---- · title=首次免费 · xy=243,440 wh=220x68 · grp=n35 · gear=Disp:guide[免费]  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=220x68 · gear=Disp:button[disabled] · rel→btnFree
  - Image `btn_blue_00`  · xy=0,0 wh=220x68 · gear=Disp:button[up,down] · rel→btnFree
  - TextField `title`  · text=首次免费 · xy=65,14 wh=88x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- TextField `txtDialogue`  · data=text=5451----<autogen-end>---- · xy=206,134 wh=296x39 · grp=n35
- TextInput `textbox`  · data=text=5451----<autogen-end>---- · xy=265,230 wh=176x36 · grp=n35
- Image `imageX`  · xy=249,232 wh=520x50 · grp=n35
- TextField `txtTips`  · data=text=9619----<autogen-end>---- · xy=202,368 wh=300x64 · grp=n35
- extGLoader `btnRandomName`  · icon=4oy3xnr3kcfoh · xy=450,202 wh=84x84 · grp=n35 · gear=Disp:arae[大陆,台服]
- Button `btnClose`  · xy=626,34 wh=50x50 · grp=n35 · gear=Disp:guide[普通,免费]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→btnClose
- TextField `n39`  · text=假装这是选中男的特效 · xy=392,16 wh=124x34 · grp=n35 · gear=Disp:sex[男]
- TextField `n40`  · text=假装这是选择女的特效 · xy=375,9 wh=124x34 · grp=n35 · gear=Disp:sex[女]
- Component `male`  · xy=520,21 wh=110x110 · grp=n35 · gear=Disp:guide[新手],Disp2:sex  · ctrl: `state`[在线,下线]
  - Image `n7`  · xy=12,13 wh=88x88 · gear=Disp:state[在线]
  - Image `bg`  · xy=12,12 wh=88x88 · gear=Disp:state[下线]
  - Component `imgHero`  · data=gearIcon=-----<autogen-end>---- · xy=14,13 wh=106x106 · gear=Icon:state · rel→male
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · data=gearIcon=0,1-ui://4oy3xnr3lqrelm89qk|ui://4oy3xnr3lqrelm89ql… · icon=4oy3xnr3lqrelm89qk · xy=55,55 wh=92x92 · gear=Icon:state · rel→male
  - Graph `effFrame`  · xy=55,55 wh=0x0
- Component `female`  · xy=520,121 wh=110x110 · grp=n35 · gear=Disp:guide[新手],Disp2:sex  · ctrl: `state`[在线,下线]
  - Image `n7`  · xy=12,13 wh=88x88 · gear=Disp:state[在线]
  - Image `bg`  · xy=12,12 wh=88x88 · gear=Disp:state[下线]
  - Component `imgHero`  · data=gearIcon=-----<autogen-end>---- · xy=14,13 wh=106x106 · gear=Icon:state · rel→female
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · data=gearIcon=0,1-ui://4oy3xnr3lqrelm89qk|ui://4oy3xnr3lqrelm89ql… · icon=4oy3xnr3lqrelm89ql · xy=55,55 wh=92x92 · gear=Icon:state · rel→female
  - Graph `effFrame`  · xy=55,55 wh=0x0
- Image `n44`  · xy=529,30 wh=92x92 · grp=n35 · gear=Disp:guide[新手],XY:sex,Disp2:sex
- Image `n45`  · xy=529,130 wh=92x92 · grp=n35 · gear=Disp:guide[新手],XY:sex,Disp2:sex
- Group `n35`  · xy=69,9 wh=700x499
- Graph `effPoint`  · xy=353,288 wh=0x0

---

## Point  `wc6v1u`

- Graph `Point`  · xy=0,0 wh=116x80

---

## TargetPoint  `oy1xi`

- extGLoader `Point`  · icon=4oy3xnr3e3o4p · xy=0,0 wh=116x190

---

## TextBox  `r1sj3b`

- Image `imgFrame`  · xy=0,-5 wh=435x45 · rel→txtInfo
- RichTextField `txtInfo`  · data=text=11219----<autogen-end>---- · xy=7,2 wh=417x29

---

## Tips  `lim923`

*(no children)*

---

## Txttips  `jcxflm89po`

- Image `imgBgTips`  · xy=640,652 wh=220x34 · grp=groupTips · rel→txtTip
- TextField `txtTip`  · data=text=6758----<autogen-end>----text=6758---<autogen-end>---- · xy=640,652 wh=164x29 · grp=groupTips
- Group `groupTips`  · xy=530,635 wh=220x34 · rel→

---

## zhugongtouxiang02  `m7axlm89qf`

ctrl: `state`[在线,下线]
- Image `n7`  · xy=12,13 wh=88x88 · gear=Disp:state[在线]
- Image `bg`  · xy=12,12 wh=88x88 · gear=Disp:state[下线]
- Component `imgHero`  · data=gearIcon=-----<autogen-end>---- · xy=14,13 wh=106x106 · gear=Icon:state · rel→
  - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
  - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
- extGLoader `imgFrame`  · data=gearIcon=0,1-ui://4oy3xnr3lqrelm89qk|ui://4oy3xnr3lqrelm89ql… · icon=4oy3xnr3lqrelm89qk · xy=55,55 wh=92x92 · gear=Icon:state · rel→
- Graph `effFrame`  · xy=55,55 wh=0x0

---

## zhugongtouxiang03  `m7axlm89qh`

ctrl: `state`[在线,下线]
- Image `n7`  · xy=12,13 wh=88x88 · gear=Disp:state[在线]
- Image `bg`  · xy=12,12 wh=88x88 · gear=Disp:state[下线]
- Component `imgHero`  · data=gearIcon=-----<autogen-end>---- · xy=14,13 wh=106x106 · gear=Icon:state · rel→
  - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
  - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
- extGLoader `imgFrame`  · data=gearIcon=0,1-ui://4oy3xnr3lqrelm89qk|ui://4oy3xnr3lqrelm89ql… · icon=4oy3xnr3lqrelm89qk · xy=55,55 wh=92x92 · gear=Icon:state · rel→
- Graph `effFrame`  · xy=55,55 wh=0x0

---

