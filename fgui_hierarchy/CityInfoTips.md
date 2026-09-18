# CityInfoTips  `eoc278j6`

## Assets

- **Atlas**: ``
- **Image**: `black_di`, `btn_share`, `icon_city`, `Info_bg`, `point`, `xian_h`, `xian_s`

---

## BtnShare  `mo7v0`

ctrl: `button`[up,down,over,selectedOver]
- Image `imageShare`  · xy=0,0 wh=44x44

---

## CityInfoTips  `mo7vm`

ctrl: `Type`[宫殿,城防建筑,其他] `Owner`[中立,敌对,友好]
- Image `imageBg`  · xy=247,0 wh=422x216
- Component `CityType`  · xy=265,14 wh=204x45
  - extGLoader `iconType`  · icon=eoc278j6foxkn · xy=0,6 wh=62x38 · rel→CityType
  - TextField `txtTieKuang`  · data=text=1380----<autogen-end>---- · xy=44,1 wh=127x25
  - TextField `txtTx`  · text=X:99999 · xy=44,26 wh=72x23
  - TextField `txtTy`  · text=Y:99999 · xy=118,26 wh=72x23
- Button `btnShare`  · xy=606,18 wh=44x44  · ctrl: `button`[up,down,over,selectedOver]
  - Image `imageShare`  · xy=0,0 wh=44x44
- Image `imageDi`  · xy=266,72 wh=383x36 · grp=UnionGot
- TextField `txtUnion`  · data=text=1084----<autogen-end>---- · xy=581,78 wh=59x25 · grp=UnionGot
- TextField `txtDes`  · data=text=12818----<autogen-end>---- · xy=270,78 wh=99x25 · grp=UnionGot
- Group `UnionGot`  · xy=266,72 wh=383x36 · gear=Disp:Type[宫殿]
- Image `imageDi1`  · xy=266,110 wh=383x36 · grp=CityTpye
- TextField `txtTpyeDes`  · data=text=12819----<autogen-end>---- · xy=270,116 wh=100x30 · grp=CityTpye
- TextField `txtTpye`  · data=text=3148----<autogen-end>---- · xy=541,113 wh=100x30 · grp=CityTpye · gear=Disp:Type[宫殿],Disp2:Owner
- TextField `txtTpye1`  · data=text=3145----<autogen-end>---- · xy=541,113 wh=100x30 · grp=CityTpye · gear=Disp:Type[宫殿],Disp2:Owner
- TextField `txtTpye2`  · data=text=3147----<autogen-end>---- · xy=541,113 wh=100x30 · grp=CityTpye · gear=Disp:Type[宫殿],Disp2:Owner
- Group `CityTpye`  · xy=266,110 wh=383x36 · gear=Disp:Type[宫殿]
- Image `imageDiCityBuff`  · xy=266,148 wh=383x36 · grp=CityBuff
- TextField `txtBuffDes`  · data=text=12820----<autogen-end>---- · xy=270,154 wh=100x30 · grp=CityBuff
- TextField `txtBuff`  · text=钱粮+3000/小时 · xy=465,152 wh=175x30 · grp=CityBuff
- Group `CityBuff`  · xy=266,148 wh=383x36 · gear=Disp:Type[宫殿]
- Image `imageXian1`  · xy=245,54 wh=235x2
- Image `imageXian2`  · xy=10,54 wh=2x63
- Image `imagePoint`  · xy=180,18 wh=110x76
- Image `imageDi`  · xy=267,73 wh=383x36 · grp=BuildHp
- TextField `txtHpOther`  · text=6000/6000 · xy=640,93 wh=256x29 · grp=BuildHp
- TextField `txtDes`  · data=text=3888----<autogen-end>---- · xy=271,79 wh=99x25 · grp=BuildHp
- Group `BuildHp`  · xy=267,73 wh=383x36 · gear=Disp:Type[城防建筑,其他]
- Image `imageDi1`  · xy=267,111 wh=383x36 · grp=BuildAtt
- TextField `txtAttDes`  · data=text=8546----<autogen-end>---- · xy=271,117 wh=100x30 · grp=BuildAtt
- TextField `txtNum`  · data=text=3801----<autogen-end>---- · xy=541,115 wh=100x30 · grp=BuildAtt
- Group `BuildAtt`  · xy=267,111 wh=383x36 · gear=Disp:Type[城防建筑]
- Image `imageDiCityBuff`  · xy=267,149 wh=383x36 · grp=BuildRange
- TextField `txtRangeDes`  · data=text=12821----<autogen-end>---- · xy=271,155 wh=100x30 · grp=BuildRange
- TextField `txtRangeNum`  · text=3格 · xy=466,153 wh=175x30 · grp=BuildRange
- Group `BuildRange`  · xy=267,149 wh=383x36 · gear=Disp:Type[城防建筑]

---

## CityType  `mo7v1`

- extGLoader `iconType`  · icon=eoc278j6foxkn · xy=0,6 wh=58x38 · rel→
- TextField `txtTieKuang`  · data=text=1380----<autogen-end>---- · xy=44,1 wh=127x25
- TextField `txtTx`  · text=X:99999 · xy=44,26 wh=72x23
- TextField `txtTy`  · text=Y:99999 · xy=118,26 wh=72x23

---

