# Palace  `ijviltl9`

## Assets

- **Atlas**: ``
- **Image**: `bg_city_list`, `bg_lv`, `bg_title`, `bg_title_guang`, `bg_xinxi_di`, `icon_bingying`, `icon_dangqian`, `icon_jiantou_up`, `icon_tab_dengji_00`, `icon_tab_dengji_01`, `icon_tab_xuanzhong`, `img_dian_xinxi`, `img_dian2`, `img_gcsj_hw`, `img_title`, `img_yuan`, `ng_xinxidiban`

---

## ComGongnengList  `vhhk1r`

ctrl: `lock`[未解锁,已解锁]
- Image `n16`  · xy=0,10 wh=14x10
- TextField `n7`  · data=text=12899----<autogen-end>---- · xy=18,0 wh=84x29 · gear=Color:lock · rel→n16

---

## Info  `l6qf1e`

- Image `Bg`  · xy=0,0 wh=380x39
- TextField `txtInfo`  · xy=34,5 wh=84x29
- TextField `txtLastLevel`  · data=text=3801----<autogen-end>---- · xy=292,4 wh=22x32 · rel→IconJianTou
- Image `IconJianTou`  · xy=311,4 wh=32x32 · rel→txtNowLevel
- TextField `txtNowLevel`  · xy=346,4 wh=19x32
- Image `n25`  · xy=22,15 wh=8x8

---

## Info_NewFeatures  `fk8h26`

- Image `Bg`  · xy=0,0 wh=380x39
- TextField `txtInfo`  · data=text=7091----<autogen-end>---- · xy=34,5 wh=104x29
- TextField `txtFeature`  · data=text=6216----<autogen-end>---- · xy=171,4 wh=202x32
- Image `n25`  · xy=22,15 wh=8x8

---

## text_gongneng  `o8in9`

ctrl: `lock`[未解锁,已解锁] `Now`[非当前,当前]
- Image `bg1`  · xy=69,0 wh=640x90 · rel→
- Image `bg2`  · xy=4,18 wh=55x55 · gear=Disp:lock[未解锁] · rel→bg1
- Image `bg3`  · xy=4,18 wh=55x55 · gear=Disp:lock[已解锁]
- Image `kuang`  · xy=1,15 wh=62x97 · gear=Disp:lock[已解锁]
- TextField `Ji`  · data=text=1532----<autogen-end>---- · xy=15,28 wh=32x36 · gear=Color:lock · rel→txtPalaceLevel
- TextField `txtPalaceLevel`  · data=text=3800----<autogen-end>---- · xy=21,46 wh=0x0 · gear=Color:lock,FontSz:Now
- List `InfoList`  → item: `ui://ijviltl9vhhk1r`  · xy=103,10 wh=578x70
- Graph `Line`  · xy=31,73 wh=1x42 · gear=Disp:lock[未解锁] · rel→bg2
- Image `imgNow`  · xy=681,0 wh=28x54 · gear=Disp:Now[当前]

---

## UpDone  `l6qf13`

ctrl: `bg`[隐藏,显示]
trans: `in` `out`
- Image `imgBg`  · xy=-160,-119 wh=1600x960 · gear=Disp:bg[显示]
- Graph `clickBg`  · xy=0,0 wh=1280x720 · rel→
- Image `bg`  · xy=640,369 wh=1620x366 · rel→
- Image `n34`  · xy=-63,187 wh=924x364
- Image `n43`  · xy=351,59 wh=578x182
- Image `n45`  · xy=307,81 wh=666x138
- Image `n35`  · data=src=ui/palace/img_title.png----<autogen-end>---- · xy=640,149 wh=292x88
- TextField `txtDone`  · data=text=12898----<autogen-end>---- · xy=518,3 wh=244x54 · rel→
- List `ListInfo`  → item: `ui://ijviltl9l6qf1e`  · xy=601,298 wh=380x211
- Graph `effBuild`  · xy=400,370 wh=0x0
- Graph `effText`  · xy=666,127 wh=0x0
- TextField `txtTips`  · data=text=5259----<autogen-end>---- · xy=550,560 wh=180x32 · rel→
- Image `n36`  · xy=142,127 wh=369x57 · grp=n46
- Image `n37`  · xy=768,127 wh=369x57 · grp=n46
- Group `n46`  · xy=142,127 wh=995x57
- extGLoader `BuildIcon`  · icon=ijviltl9l6qf1d · xy=259,233 wh=280x280
- Image `n48`  · xy=601,232 wh=380x60 · grp=groupLv
- Image `n49`  · xy=656,263 wh=259x4 · grp=groupLv
- Image `JianTou3`  · xy=795,255 wh=14x18 · grp=groupLv
- Image `JianTou2`  · xy=781,255 wh=14x18 · grp=groupLv
- Image `JianTou1`  · xy=767,255 wh=14x18 · grp=groupLv
- Image `n31`  · xy=615,237 wh=52x52 · grp=groupLv
- Image `n32`  · xy=916,237 wh=52x52 · grp=groupLv
- TextField `LevelOld`  · data=text=5973----<autogen-end>---- · xy=619,235 wh=45x54 · grp=groupLv
- TextField `LevelNew`  · data=text=5973----<autogen-end>---- · xy=920,235 wh=45x54 · grp=groupLv
- Group `groupLv`  · xy=601,232 wh=380x60
- Graph `effLevel`  · xy=942,263 wh=0x0

---

