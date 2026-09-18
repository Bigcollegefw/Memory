# MineralsInfoTips  `s1vavj75`

## Assets

- **Atlas**: ``
- **Image**: `black_di`, `btn_detail`, `btn_share`, `icon_mj`, `icon_nt`, `icon_tk`, `Info_bg`, `jdt_bg`, `jdt_green`, `point`, `xian_h`, `xian_s`

---

## BtnDetail  `kikoe`

ctrl: `button`[up,down,over,selectedOver]
- Image `imageDetail`  · xy=0,0 wh=44x44

---

## BtnShare  `kikod`

ctrl: `button`[up,down,over,selectedOver]
- Image `imgShare`  · xy=0,0 wh=44x44

---

## MineralsInfoTips  `kiko0`

ctrl: `union`[否,是] `people`[否,是]
- Image `imageBg`  · xy=128,0 wh=422x200 · gear=Disp:people[否]
- Image `imageBg1`  · xy=128,0 wh=422x244 · gear=Disp:people[是]
- Component `MineralsInfo`  · xy=147,14 wh=221x45  · ctrl: `type`[铁矿,农田,民居]
  - extGLoader `iconType`  · data=gearIcon=1,2-ui://s1vavj75kikob|ui://s1vavj75kikoc----<autog… · icon=s1vavj75kiko5 · xy=1,5 wh=79x38 · gear=Disp:type[铁矿,农田,民居],Icon:type · rel→MineralsInfo
  - TextField `txtTieKuang`  · text=%s级铁矿 · xy=43,1 wh=127x25 · gear=Disp:type[铁矿]
  - TextField `txtNongTian`  · text=%s级农田 · xy=39,1 wh=115x25 · gear=Disp:type[农田]
  - TextField `txtMinJu`  · text=%s级民居 · xy=39,1 wh=127x25 · gear=Disp:type[民居]
  - TextField `txtTx`  · text=X:99999 · xy=43,26 wh=72x23
  - TextField `txtTy`  · text=Y:99999 · xy=116,26 wh=72x23
- Image `imageUnionDi`  · xy=148,67 wh=384x36 · grp=Union
- TextField `txtTitle1`  · data=text=5022----<autogen-end>---- · xy=156,71 wh=91x31 · grp=Union
- TextField `txtNone`  · data=text=1084----<autogen-end>---- · xy=494,71 wh=24x31 · grp=Union · gear=Disp:union[否]
- TextField `txtUnionName`  · data=text=1967----<autogen-end>---- · xy=380,71 wh=138x31 · grp=Union · gear=Disp:union[是]
- Group `Union`  · xy=148,67 wh=384x36
- Image `imageNumDi`  · xy=148,105 wh=384x36
- TextField `txtTitle2`  · data=text=5023----<autogen-end>---- · xy=156,109 wh=91x31
- TextField `txtResNumber`  · text=12万 · xy=380,109 wh=138x31
- Image `imagePeopleDi`  · xy=148,143 wh=384x36 · grp=People
- TextField `txtTitle3`  · data=text=5024----<autogen-end>---- · xy=156,148 wh=91x31 · grp=People
- TextField `txtNone`  · data=text=1084----<autogen-end>---- · xy=494,148 wh=24x31 · grp=People · gear=Disp:people[否]
- TextField `txtPeopleName`  · xy=380,148 wh=138x31 · grp=People · gear=Disp:people[是]
- Group `People`  · xy=148,143 wh=384x36
- Button `btnShare`  · xy=481,14 wh=44x44  · ctrl: `button`[up,down,over,selectedOver]
  - Image `imgShare`  · xy=0,0 wh=44x44
- Button `btnDetail`  · xy=430,14 wh=44x44  · ctrl: `button`[up,down,over,selectedOver]
  - Image `imageDetail`  · xy=0,0 wh=44x44
- Image `imageXian1`  · xy=125,65 wh=117x2
- Image `imageXian2`  · xy=8,65 wh=2x63
- Image `imagePoint`  · xy=60,29 wh=110x76
- ProgressBar `ProBarWork`  · xy=200,193 wh=296x24 · grp=RestTime
  - Image `imageBg`  · xy=0,0 wh=296x24 · rel→ProBarWork
  - Image `imageJinDu`  · xy=0,0 wh=296x24
- TextField `txtTime`  · text=%s时%s分%s秒 · xy=301,195 wh=93x20 · grp=RestTime
- Group `RestTime`  · xy=200,193 wh=296x24 · gear=Disp:people[是]

---

## MineralsType  `kikoa`

ctrl: `type`[铁矿,农田,民居]
- extGLoader `iconType`  · data=gearIcon=1,2-ui://s1vavj75kikob|ui://s1vavj75kikoc----<autog… · icon=s1vavj75kiko5 · xy=1,5 wh=58x38 · gear=Disp:type[铁矿,农田,民居],Icon:type · rel→
- TextField `txtTieKuang`  · text=%s级铁矿 · xy=43,1 wh=127x25 · gear=Disp:type[铁矿]
- TextField `txtNongTian`  · text=%s级农田 · xy=39,1 wh=115x25 · gear=Disp:type[农田]
- TextField `txtMinJu`  · text=%s级民居 · xy=39,1 wh=127x25 · gear=Disp:type[民居]
- TextField `txtTx`  · text=X:99999 · xy=43,26 wh=72x23
- TextField `txtTy`  · text=Y:99999 · xy=116,26 wh=72x23

---

## ProgressBarWork  `twjdh`

- Image `imageBg`  · xy=0,0 wh=296x24 · rel→
- Image `imageJinDu`  · xy=0,0 wh=296x24

---

