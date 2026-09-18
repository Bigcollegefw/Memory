# Login  `8p5op38d`

## Assets

- **Atlas**: ``
- **Image**: `baoman`, `bg_denglu_di`, `bg_login`, `bg_quanping_01`, `bg_xuanqu`, `bg_yuxuan`, `btn_diban`, `btn_qq`, `btn_wx`, `icon_16tip`, `icon_clean_01`, `icon_gonggao_01`, `icon_huanqu`, `icon_qq`, `icon_sao`, `icon_scrz`, `icon_wx`, `icon_yinzhang`, `icon_zhanghao_01`, `img_18+_01`, `img_18+_02`, `liuchang`, `LOGO 18+`, `logo1`, `logo12`, `logo2`, `weihu`, `yongji`

---

## btnYearsTip  `mauf3w`

ctrl: `button`[up,down,over,selectedOver] `sever`[大陆,东南亚] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n0`  · xy=40,52 wh=81x103 · grp=n2 · gear=Disp:sever[大陆]
- Image `n1`  · xy=0,-1 wh=201x74 · grp=n2 · gear=Disp:sever[东南亚]
- Group `n2`  · xy=0,0 wh=81x103 · rel→
- Image `n3`  · xy=0,-30 wh=113x131 · gear=Disp:area[kr]

---

## ButtonAccount  `rgdl37`

ctrl: `button`[up,down,over,selectedOver]
- extGLoader `icon`  · icon=8p5op38djs4m41 · xy=17,3 wh=50x50 · rel→
- TextField `title`  · data=text=2895----<autogen-end>---- · xy=-8,45 wh=104x29 · rel→

---

## ButtonChangeSrv  `lpq020`

ctrl: `button`[up,down,over,selectedOver]
- Graph `n0`  · xy=0,0 wh=404x45 · gear=Disp:button[up] · rel→
- Graph `n1`  · xy=0,0 wh=404x45 · gear=Disp:button[over] · rel→
- TextField `title`  · data=text=1710----<autogen-end>---- · xy=298,23 wh=48x32
- Image `n5`  · xy=327,6 wh=28x32

---

## ButtonEnter  `rgdl38`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=2,2 wh=344x60 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=2,2 wh=344x60 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · xy=0,5 wh=348x51 · rel→
- extGLoader `icon`  · xy=0,0 wh=348x64 · rel→
- Graph `effBtn`  · xy=171,29 wh=0x0

---

## ButtonLoginTencent  `kmc43o`

ctrl: `button`[up,down,over,selectedOver] `Type`[QQ,微信]
- extGLoader `n7`  · data=gearIcon=1-ui://8p5op38dzig33t----<autogen-end>---- · icon=8p5op38dzig33s · xy=0,0 wh=286x53 · gear=Icon:Type
- extGLoader `n3`  · data=gearIcon=0,1-ui://8p5op38dzig33u|ui://8p5op38dzig33r----<aut… · icon=8p5op38dzig33u · xy=71,14 wh=27x29 · gear=Icon:Type
- TextField `n5`  · data=text=12779----gearText=1-text_12779----<autogen-end>---- · text=QQ登录 · xy=112,9 wh=98x42 · gear=Text:Type

---

## ComponentYearsTip  `mauf3x`

- Label `n0`  · data=title=5844----<autogen-end>---- · title=适龄提示 · xy=-96,-85 wh=1280x720  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→n0
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→n0
  - TextField `title`  · text=适龄提示 · xy=592,62 wh=94x42 · rel→n0
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→n0  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→n0  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→n0
- Component `ComTxt`  · xy=33,48 wh=1030x460
  - TextField `n0`  · xy=0,0 wh=815x29

---

## ComTxt  `mauf3y`

- TextField `n0`  · xy=0,0 wh=815x29

---

## Login  `lpq0t`

ctrl: `panel`[noLogin,hasLogin,tencent,pc] `HasWeChat`[有微信,无微信] `state`[流畅,拥挤,爆满,维护] `package`[normal,ymxy] `pkg`[霸王之业,代号九州] `Server`[无,预选] `showScan`[否,是] `area`[cn,zh,vi,th,en,kr,jp]
- Graph `n67`  · xy=640,360 wh=1622x960 · rel→
- extGLoader `loaderBg`  · xy=640,360 wh=1620x960 · rel→
- extGLoader `imgBg`  · icon=8p5op38dfkfp4c · xy=640,360 wh=1620x960 · rel→
- Image `imgZheZhao`  · xy=-360,529 wh=2000x193 · grp=groupBottom · rel→
- TextField `txttips12`  · text=游戏著作权人：广东星辉天拓互动娱乐有限公司  软件著作权登记… · xy=149,672 wh=982x45 · grp=groupBottom · gear=Disp:pkg[霸王之业] · rel→
- TextField `txttips6`  · data=text=12774----<autogen-end>---- · xy=640,662 wh=1066x22 · grp=groupBottom · gear=XY:pkg · rel→
- TextField `txttips10`  · data=text=12775----<autogen-end>---- · xy=107,602 wh=1065x52 · grp=groupBottom · gear=XY:pkg · rel→
- Group `groupBottom`  · xy=-360,529 wh=2000x193
- Graph `line`  · xy=419,671 wh=1x34
- extGLoader `n57`  · icon=hz0pqm7nvl991w9zokg · xy=14,9 wh=170x100 · rel→
- Image `n25`  · xy=469,476 wh=342x44 · grp=groupNoLogin
- Button `btnAccount`  · data=icon=ui/login/txt_login.png----<autogen-end>---- · icon=bav2t8sjnhi4ubin6b · xy=466,531 wh=348x64 · grp=groupNoLogin · gear=Disp:panel[noLogin]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=2,2 wh=344x60 · gear=Disp:button[up,over] · rel→btnAccount
  - Image `n1`  · xy=2,2 wh=344x60 · gear=Disp:button[down,selectedOver] · rel→btnAccount
  - TextField `title`  · xy=0,5 wh=348x51 · rel→btnAccount
  - extGLoader `icon`  · icon=bav2t8sjnhi4ubin6b · xy=0,0 wh=348x64 · rel→btnAccount
  - Graph `effBtn`  · xy=171,29 wh=0x0
- TextField `txtDesc`  · data=text=1714----<autogen-end>---- · xy=645,499 wh=92x32 · grp=groupNoLogin
- Group `groupNoLogin`  · xy=466,476 wh=348x119 · gear=Disp:panel[noLogin] · rel→
- Image `n26`  · xy=459,442 wh=342x44 · grp=groupHasLogin
- Button `btnEnter`  · data=icon=ui/login/txt_startgame.png----<autogen-end>---- · icon=bav2t8sjnhi4ubin6c · xy=456,498 wh=348x64 · grp=groupHasLogin · gear=Disp:panel[hasLogin]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=2,2 wh=344x60 · gear=Disp:button[up,over] · rel→btnEnter
  - Image `n1`  · xy=2,2 wh=344x60 · gear=Disp:button[down,selectedOver] · rel→btnEnter
  - TextField `title`  · xy=0,5 wh=348x51 · rel→btnEnter
  - extGLoader `icon`  · icon=bav2t8sjnhi4ubin6c · xy=0,0 wh=348x64 · rel→btnEnter
  - Graph `effBtn`  · xy=171,29 wh=0x0
- TextField `txtSrvName`  · xy=534,447 wh=192x32 · grp=groupHasLogin
- Graph `effLogin`  · xy=636,533 wh=0x0 · grp=groupHasLogin
- Button `btnChangeSrv`  · xy=427,442 wh=404x45 · grp=groupHasLogin  · ctrl: `button`[up,down,over,selectedOver]
  - Graph `n0`  · xy=0,0 wh=404x45 · gear=Disp:button[up] · rel→btnChangeSrv
  - Graph `n1`  · xy=0,0 wh=404x45 · gear=Disp:button[over] · rel→btnChangeSrv
  - TextField `title`  · data=text=1710----<autogen-end>---- · xy=298,23 wh=48x32
  - Image `n5`  · xy=327,6 wh=28x32
- extGLoader `imgServerStatus`  · data=gearIcon=1,2,3-ui://8p5op38dfrl246|ui://8p5op38dfrl244|ui://… · icon=8p5op38dlpq019 · xy=488,454 wh=24x25 · grp=groupHasLogin · gear=Icon:state
- TextField `n20`  · data=text=2152----gearText=1,2,3-text_2151|text_2150|text_2153-te… · text=流畅 · xy=436,448 wh=48x32 · grp=groupHasLogin · gear=Color:state,Text:state
- Image `bgServer`  · xy=460,442 wh=26x50 · grp=groupHasLogin · gear=Disp:Server[预选]
- TextField `txtYu`  · data=text=10051----<autogen-end>---- · xy=460,446 wh=26x32 · grp=groupHasLogin · gear=Disp:Server[预选]
- TextField `txtBooking`  · data=text=10388----<autogen-end>---- · xy=419,410 wh=423x29 · grp=groupHasLogin · gear=Disp:Server[预选]
- Group `groupHasLogin`  · xy=419,410 wh=423x152 · gear=Disp:panel[hasLogin] · rel→
- Button `btnChangeAccount`  · data=title=2884----<autogen-end>---- · title=切换账号 · icon=8p5op38djs4m43 · xy=1190,23 wh=86x80 · grp=groupBtn · gear=Disp:panel[hasLogin,pc]  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=8p5op38djs4m43 · xy=17,3 wh=50x50 · rel→btnChangeAccount
  - TextField `title`  · data=text=2895----<autogen-end>---- · text=切换账号 · xy=-8,45 wh=104x29 · rel→btnChangeAccount
- Button `btnGonggao`  · data=title=1711----selectedTitle=1711----<autogen-end>---- · title=公告 · icon=8p5op38djs4m42 · xy=1190,23 wh=86x80 · grp=groupBtn  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=8p5op38djs4m42 · xy=17,3 wh=50x50 · rel→btnGonggao
  - TextField `title`  · data=text=2895----<autogen-end>---- · text=公告 · xy=-8,45 wh=104x29 · rel→btnGonggao
- Button `btnClean`  · data=title=2895----<autogen-end>---- · title=清缓存 · icon=8p5op38djs4m41 · xy=1190,103 wh=86x80 · grp=groupBtn  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=8p5op38djs4m41 · xy=17,3 wh=50x50 · rel→btnClean
  - TextField `title`  · data=text=2895----<autogen-end>---- · text=清缓存 · xy=-8,45 wh=104x29 · rel→btnClean
- Button `btnCommit`  · data=title=2895----<autogen-end>---- · title=清缓存 · icon=8p5op38di8db4g · xy=1190,183 wh=86x80 · grp=groupBtn  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=8p5op38di8db4g · xy=17,3 wh=50x50 · rel→btnCommit
  - TextField `title`  · data=text=2895----<autogen-end>---- · text=清缓存 · xy=-8,45 wh=104x29 · rel→btnCommit
- Button `btnSaoMa`  · data=title=1711----selectedTitle=1711----<autogen-end>---- · title=公告 · icon=8p5op38djq9r4b · xy=1190,343 wh=86x80 · grp=groupBtn · gear=Disp:showScan[是],Disp2:panel  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=8p5op38djq9r4b · xy=17,3 wh=50x50 · rel→btnSaoMa
  - TextField `title`  · data=text=2895----<autogen-end>---- · text=公告 · xy=-8,45 wh=104x29 · rel→btnSaoMa
- Group `groupBtn`  · xy=1190,23 wh=86x240 · rel→
- Button `btnqqLogin`  · xy=326,523 wh=286x53 · gear=Disp:panel[tencent],XY:HasWeChat · rel→  · ctrl: `button`[up,down,over,selectedOver] `Type`[QQ,微信]
  - extGLoader `n7`  · data=gearIcon=1-ui://8p5op38dzig33t----<autogen-end>---- · icon=8p5op38dzig33s · xy=0,0 wh=286x53 · gear=Icon:Type
  - extGLoader `n3`  · data=gearIcon=0,1-ui://8p5op38dzig33u|ui://8p5op38dzig33r----<aut… · icon=8p5op38dzig33u · xy=71,14 wh=27x29 · gear=Icon:Type
  - TextField `n5`  · data=text=12779----gearText=1-text_12779----<autogen-end>---- · text=QQ登录 · xy=112,9 wh=98x42 · gear=Text:Type
- Button `btnWeiXinLogin`  · xy=708,523 wh=286x53 · grp=n49 · gear=Disp:panel[tencent]  · ctrl: `button`[up,down,over,selectedOver] `Type`[QQ,微信]
  - extGLoader `n7`  · data=gearIcon=1-ui://8p5op38dzig33t----<autogen-end>---- · icon=8p5op38dzig33t · xy=0,0 wh=286x53 · gear=Icon:Type
  - extGLoader `n3`  · data=gearIcon=0,1-ui://8p5op38dzig33u|ui://8p5op38dzig33r----<aut… · icon=8p5op38dzig33r · xy=71,14 wh=33x26 · gear=Icon:Type
  - TextField `n5`  · data=text=12779----gearText=1-text_12779----<autogen-end>---- · text=微信登录 · xy=112,9 wh=124x42 · gear=Text:Type
- Group `n49`  · xy=708,523 wh=286x53 · gear=Disp:HasWeChat[有微信] · rel→
- Button `n50`  · xy=13,606 wh=81x103 · rel→n2,  · ctrl: `button`[up,down,over,selectedOver] `sever`[大陆,东南亚] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n0`  · xy=40,52 wh=81x103 · grp=n2 · gear=Disp:sever[大陆]
  - Image `n1`  · xy=0,-1 wh=201x74 · grp=n2 · gear=Disp:sever[东南亚]
  - Group `n2`  · xy=0,0 wh=81x103 · rel→n50
  - Image `n3`  · xy=0,-30 wh=113x131 · gear=Disp:area[kr]
- RichTextField `ptoTxt`  · xy=270,592 wh=796x26 · grp=n53
- Button `btnPrivacyAgreement`  · xy=213,576 wh=60x60 · grp=n53  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=10,10 wh=40x40 · rel→n5,btnPrivacyAgreement
  - Image `gou`  · xy=12,13 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,btnPrivacyAgreement
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]
- Group `n53`  · xy=213,576 wh=853x60 · gear=Disp:panel[noLogin,tencent] · rel→

---

## StudioLogo  `d5pp3b`

trans: `t0`
- Graph `imgBg`  · xy=-150,-120 wh=1580x960 · rel→
- Image `n4`  · xy=713,302 wh=414x116 · rel→
- Image `n5`  · xy=215,278 wh=331x160 · rel→

---

## Tip  `pk4831`

trans: `out`
- Image `imgBg`  · xy=0,0 wh=1280x720 · rel→
- TextField `txtComment`  · data=text=12776----<autogen-end>---- · xy=357,251 wh=564x261 · grp=Comment
- Image `n4`  · xy=791,205 wh=12x20 · grp=Comment
- TextField `txtTitle`  · data=text=12777----<autogen-end>---- · xy=500,169 wh=280x62 · grp=Comment
- TextField `n8`  · data=text=12778----<autogen-end>---- · xy=370,516 wh=551x34 · grp=Comment · rel→
- Group `Comment`  · xy=357,169 wh=564x381 · rel→

---

