# LoginAccount  `2h8h0r9b`

## Assets

- **Atlas**: ``
- **Image**: `account`, `btn_return`, `he_btn`, `he_btn2`, `icon_lock`, `icon_xiala`, `icon_xianshi`, `icon_zhanghao`, `icon_zhanghao2`, `sc_btn1`, `sc_btn2`, `xq_btn1`, `xq_btn2`

---

## ButtonChangeAccount  `q3hw1q`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=54x54 · rel→

---

## ButtonChangeSrv  `q3hw1o`

ctrl: `button`[up,down,over,selectedOver]
- Graph `n0`  · xy=0,0 wh=70x45 · gear=Disp:button[up] · rel→
- Graph `n1`  · xy=0,0 wh=70x45 · gear=Disp:button[over] · rel→
- TextField `title`  · data=text=1710----<autogen-end>---- · xy=35,22 wh=41x29

---

## ButtonClose  `q3hw1n`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=50x44 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=50x44 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · xy=0,0 wh=50x44 · rel→

---

## ButtonConfirm  `q3hw1m`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=185x54 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=-9,-5 wh=204x64 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · xy=0,0 wh=185x54 · rel→

---

## ButtonLogin  `q3hw1l`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=0x0 · gear=Disp:button[up] · rel→
- Image `n1`  · xy=0,0 wh=0x0 · gear=Disp:button[down,selectedOver] · rel→
- Image `n2`  · xy=0,0 wh=0x0 · gear=Disp:button[over] · rel→

---

## ButtonMima  `ju2z39`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=8,10 wh=34x30 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=8,10 wh=34x30 · gear=Disp:button[down,selectedOver] · rel→

---

## ButtonNotice  `q3hw1k`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=58x58 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=58x58 · gear=Disp:button[down,selectedOver] · rel→

---

## ButtonReturn  `q3hw1p`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=110x50 · rel→

---

## ButtonXiala  `ju2z38`

ctrl: `button`[up,down]
- Image `n0`  · xy=25,25 wh=30x30 · gear=Disp:button[up] · rel→
- Image `n1`  · xy=10,10 wh=30x30 · gear=Disp:button[down] · rel→

---

## comAccount  `dsjl3a`

- Graph `n1`  · xy=0,0 wh=470x50 · rel→
- TextField `txtAccount`  · text=1111111111 · xy=48,7 wh=351x36
- Image `n3`  · xy=8,10 wh=30x30

---

## LoginAccount  `q3hw32`

ctrl: `DrapAccount`[隐藏账号记录,显示账号记录]
- Label `imgBgkuang`  · data=title=1725----<autogen-end>---- · title=账号登录 · xy=-299,-150 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→imgBgkuang
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=账号登录 · xy=639,172 wh=124x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=708,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- Image `n30`  · xy=101,111 wh=480x48
- Image `n31`  · xy=101,184 wh=480x48
- TextInput `inputAccount`  · xy=156,119 wh=350x31
- TextInput `inputPassword`  · data=prompt=14248----<autogen-end>---- · xy=156,194 wh=338x29
- Image `imgIcon1`  · xy=114,120 wh=30x30
- Image `imgIcon2`  · xy=114,193 wh=30x30
- Button `btnConfirm`  · data=title=1713----<autogen-end>---- · title=登录 · xy=349,311 wh=238x68  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnConfirm
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnConfirm
  - TextField `title`  · text=登录 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnConfirm
- Button `btnXiala`  · xy=526,110 wh=50x50  · ctrl: `button`[up,down]
  - Image `n0`  · xy=25,25 wh=30x30 · gear=Disp:button[up] · rel→btnXiala
  - Image `n1`  · xy=10,10 wh=30x30 · gear=Disp:button[down] · rel→btnXiala
- Button `btnRegister`  · data=title=14245----<autogen-end>---- · title=新用户注册 · xy=94,311 wh=238x68  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnRegister
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnRegister
  - TextField `title`  · text=新用户注册 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnRegister
- Button `btnXianshiMima`  · xy=527,183 wh=50x50  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=8,10 wh=34x30 · gear=Disp:button[up,over] · rel→btnXianshiMima
  - Image `n1`  · xy=8,10 wh=34x30 · gear=Disp:button[down,selectedOver] · rel→btnXianshiMima
- Graph `n23`  · xy=101,159 wh=480x232 · grp=n25
- List `listAccount`  → item: `ui://2h8h0r9bdsjl3a`  · xy=106,162 wh=470x221 · grp=n25
- Group `n25`  · xy=101,159 wh=480x232 · gear=Disp:DrapAccount[显示账号记录]
- Graph `touchCloseNewbie`  · xy=409,17 wh=178x37

---

## Register  `lx8a3b`

- Label `n0`  · title=账号注册 · xy=-299,-150 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→n0
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=账号注册 · xy=639,172 wh=124x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=708,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- Image `imgDi1`  · xy=114,89 wh=459x52
- TextInput `inputAccount`  · data=prompt=1726----<autogen-end>---- · xy=159,101 wh=338x29
- Image `imgIcon1`  · xy=122,102 wh=30x30
- Image `imgDi2`  · xy=114,162 wh=459x52
- TextInput `inputPassword`  · data=prompt=1727----<autogen-end>---- · xy=162,174 wh=338x29
- Image `imgIcon2`  · xy=125,175 wh=30x30
- Button `btnXianshiMima`  · xy=531,171 wh=50x50  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=8,10 wh=34x30 · gear=Disp:button[up,over] · rel→btnXianshiMima
  - Image `n1`  · xy=8,10 wh=34x30 · gear=Disp:button[down,selectedOver] · rel→btnXianshiMima
- Image `imgDi3`  · xy=114,234 wh=459x52
- TextInput `inputRealName`  · data=prompt=12816----<autogen-end>---- · xy=162,246 wh=338x29
- Image `imgIcon3`  · xy=125,247 wh=30x30
- Button `btnConfirm`  · title=注册并登录 · xy=225,318 wh=238x68  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=238x68 · gear=Disp:button[disabled] · rel→btnConfirm
  - Image `btn_blue_00`  · xy=0,0 wh=238x68 · gear=Disp:button[up,down] · rel→btnConfirm
  - TextField `title`  · text=注册并登录 · xy=46,14 wh=144x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00

---

