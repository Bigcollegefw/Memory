# PreDownload  `x8q3e7kt`

## Assets

- **Atlas**: ``, ``, ``
- **Image**: `bg_ewm`, `bg_ewm2`, `bg_jldi_0`, `bg_tc`, `bg_tc2`, `bg_tc3`, `bg_time`, `bg_tips_02`, `bg_xx`, `bg_xx01`, `bg_zhutu`, `bg_zhutu_kr`, `btn_gz`, `btn_gz2`, `btn_zy`, `fb`, `icon_bx`, `icon_discord`, `icon_dy`, `icon_facebook`, `icon_kf`, `icon_naver`, `icon_wx`, `icon_xcx`, `line`

---

## Btnbangding0  `i5pjs`

ctrl: `button`[up,down] `state`[未激活,已激活]
- Image `btn_blue_00`  · xy=0,0 wh=310x76 · gear=Disp:state[已激活]
- Image `btn_yellow_00`  · xy=0,0 wh=310x76
- Graph `graphEff`  · xy=128,35 wh=0x0
- Component `comRedPoint`  · xy=183,35 wh=0x0 · rel→
- extGLoader `icon`  · icon=x8q3e7kti5pjt · xy=55,20 wh=36x36 · grp=n13
- TextField `title`  · data=text=15032----<autogen-end>---- · xy=173,36 wh=164x52 · grp=n13 · rel→btn_yellow_00
- Group `n13`  · xy=55,10 wh=200x52 · rel→

---

## Btnbangding1  `i5pju`

ctrl: `button`[up,down] `state`[未激活,已激活]
- Image `btn_blue_00`  · xy=8,1 wh=321x81 · gear=Disp:state[已激活] · rel→
- Image `btn_yellow_00`  · xy=0,0 wh=310x76
- Graph `graphEff`  · xy=128,35 wh=0x0
- Component `comRedPoint`  · xy=311,10 wh=0x0 · rel→
- Image `n13`  · xy=81,20 wh=36x36 · grp=n14
- TextField `title`  · data=text=15033----<autogen-end>---- · xy=177,36 wh=121x54 · grp=n14 · rel→btn_yellow_00
- Group `n14`  · xy=81,9 wh=157x54 · rel→

---

## BtnGuanZhu  `i5pjj`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=315x92 · rel→
- TextField `title`  · data=text=14415----<autogen-end>---- · xy=92,24 wh=132x44 · rel→

---

## BynZhaoYun_Kr  `wqod16`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=462x64 · rel→

---

## ConfirmBg_L3  `i5pjb`

ctrl: `Detail`[无,有] `Close`[有,无]
- Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
- Graph `maskBlockTouch`  · xy=-170,99 wh=1001x443 · rel→imgGzh
- Image `imgGzh`  · xy=-170,99 wh=1620x422 · rel→
- TextField `title`  · xy=582,62 wh=115x42 · rel→
- Button `close`  · xy=1175,97 wh=50x50 · gear=Disp:Close[有] · rel→  · ctrl: `button`[up,down] `bg`[无,有]
  - Image `bgBtn`  · xy=-2,-1 wh=55x52 · gear=Disp:bg[有] · rel→close
  - Image `btnClose`  · xy=-2,-1 wh=55x52
- Button `btnDetail`  · xy=134,110 wh=56x56 · gear=Disp:Detail[有] · rel→  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail

---

## Main  `i5pj6`

ctrl: `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- Graph `imgBg`  · xy=-160,-120 wh=1600x960 · rel→
- Label `n177`  · xy=0,-3 wh=1280x720 · gear=Disp:area[cn,zh,vi,th,en,jp] · rel→  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=-170,99 wh=1001x443 · rel→imgGzh
  - Image `imgGzh`  · xy=-170,99 wh=1620x422 · rel→n177
  - TextField `title`  · xy=582,62 wh=115x42 · rel→n177
  - Button `close`  · xy=1175,97 wh=50x50 · gear=Disp:Close[有] · rel→n177  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=-2,-1 wh=55x52 · gear=Disp:bg[有] · rel→close
    - Image `btnClose`  · xy=-2,-1 wh=55x52
  - Button `btnDetail`  · xy=134,110 wh=56x56 · gear=Disp:Detail[有] · rel→n177  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
- Image `bgKr`  · xy=139,100 wh=1002x442 · gear=Disp:area[kr] · rel→
- extGLoader `imgLogo`  · icon=bav2t8sjdlpg3 · xy=155,109 wh=218x116 · rel→
- Image `n188`  · xy=370,44 wh=540x38 · grp=groupTimer · rel→n192
- TextField `n189`  · data=text=15050----<autogen-end>---- · xy=450,45 wh=142x36 · grp=n192
- TextField `txtTimer`  · xy=592,45 wh=237x36 · grp=n192 · rel→n189
- Group `n192`  · xy=450,45 wh=379x36 · grp=groupTimer · rel→n188
- Group `groupTimer`  · xy=370,44 wh=540x38 · rel→
- Graph `n195`  · xy=135,304 wh=997x114 · grp=n181
- Image `txtTitle01`  · data=src=ui/predownload/txt_01.png----<autogen-end>---- · xy=645,314 wh=916x106 · grp=n181
- Group `n181`  · xy=135,304 wh=997x116 · gear=XY:area · rel→
- Button `btnZyKr`  · xy=258,432 wh=770x64 · grp=n187 · gear=Disp:area[kr] · rel→n185  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=770x64 · rel→btnZyKr
- Image `n194`  · xy=212,435 wh=856x58 · grp=n187 · gear=Disp:area[cn,zh,vi,th,en,jp] · rel→n185
- extGLoader `icon`  · icon=x8q3e7ktr3c012 · xy=253,434 wh=62x52 · grp=n187 · gear=Disp:area[cn,zh,vi,th,en,jp] · rel→n185
- Image `n185`  · data=src=ui/predownload/txt_02.png----<autogen-end>---- · xy=323,458 wh=664x46 · grp=n187 · rel→n194
- Group `n187`  · xy=212,432 wh=856x64 · gear=XY:area · rel→
- Button `btnWeb1`  · xy=289,524 wh=336x82 · grp=groupBtn  · ctrl: `button`[up,down] `state`[未激活,已激活]
  - Image `btn_blue_00`  · xy=8,1 wh=321x81 · gear=Disp:state[已激活] · rel→btnWeb1
  - Image `btn_yellow_00`  · xy=0,0 wh=310x76
  - Graph `graphEff`  · xy=128,35 wh=0x0
  - Component `comRedPoint`  · xy=311,10 wh=0x0 · rel→btnWeb1
  - Image `n13`  · xy=81,20 wh=36x36 · grp=n14
  - TextField `title`  · data=text=15033----<autogen-end>---- · xy=177,36 wh=121x54 · grp=n14 · rel→btn_yellow_00
  - Group `n14`  · xy=81,9 wh=157x54 · rel→btnWeb1
- Button `btnWeb2`  · data=gearIcon=5-ui://x8q3e7ktwqod14----<autogen-end>---- · icon=x8q3e7kti5pjt · xy=680,524 wh=310x76 · grp=groupBtn · gear=Icon:area  · ctrl: `button`[up,down] `state`[未激活,已激活]
  - Image `btn_blue_00`  · xy=0,0 wh=310x76 · gear=Disp:state[已激活]
  - Image `btn_yellow_00`  · xy=0,0 wh=310x76
  - Graph `graphEff`  · xy=128,35 wh=0x0
  - Component `comRedPoint`  · xy=183,35 wh=0x0 · rel→btnWeb2
  - extGLoader `icon`  · icon=x8q3e7kti5pjt · xy=55,20 wh=36x36 · grp=n13
  - TextField `title`  · data=text=15032----<autogen-end>---- · xy=173,36 wh=164x52 · grp=n13 · rel→btn_yellow_00
  - Group `n13`  · xy=55,10 wh=200x52 · rel→btnWeb2
- Group `groupBtn`  · xy=289,524 wh=701x82 · gear=XY:area · rel→
- TextField `n196`  · data=text=15525----<autogen-end>---- · xy=178,607 wh=919x92 · gear=Disp:area[cn,zh,vi,th,en,jp] · rel→
- Graph `click0`  · xy=0,662 wh=125x56 · rel→

---

