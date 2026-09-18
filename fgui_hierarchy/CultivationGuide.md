# CultivationGuide  `ayp5qba1`

## Assets

- **Atlas**: ``
- **Image**: `bg_bg`, `bg_list`, `bg_tips_diban`, `bg_tisheng_diban`, `bg_tisheng_diban_01`, `bg_tishengfangfa`, `bg_tishengfangfa_line`, `bg_tjtisheng_diban`, `bg_xuanzhong`, `bg_zwicon`, `btn_close_02`, `btn_jiantou`, `btn_jiantou_01`, `btn_tongyong_l1_00`, `btn_weixuanzhong`, `btn_xuanzhong`, `icon_lock`, `txt_djqs`, `txt_sbnbjcs`

---

## ButtonAttack  `q97c23`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=0,0 wh=246x58 · rel→
- TextField `title`  · data=text=3409----<autogen-end>---- · xy=77,13 wh=92x32

---

## ButtonCancel  `q97c24`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=0,0 wh=246x58
- TextField `title`  · data=text=10304----<autogen-end>---- · xy=78,12 wh=92x32

---

## ButtonClose  `q97c20`

ctrl: `button`[up,down,over]
- Image `n2`  · xy=0,0 wh=50x50

---

## ButtonGO  `lirf2k`

ctrl: `button`[up,down,over,selectedOver]
- TextField `n3`  · data=text=1088----<autogen-end>---- · xy=5,-6 wh=48x32
- Image `n4`  · xy=56,5 wh=18x14

---

## ButtonGuides  `q97cw`

ctrl: `button`[up,down,over,selectedOver] `isLess`[满足,不满足] `isSelected`[选中,未选中] `inNeed`[需要,不需要]
- Image `n0`  · xy=4,4 wh=310x80 · gear=Disp:button[up,down,over,selectedOver]
- TextField `GuideName`  · data=text=8664----<autogen-end>---- · xy=15,10 wh=92x32 · rel→n0
- TextField `GuideScript`  · data=text=11419----<autogen-end>---- · xy=15,45 wh=48x32 · rel→n0
- Image `n1`  · xy=-1,-1 wh=320x92 · gear=Disp:isSelected[选中]
- TextField `n5`  · text=9999999 · xy=97,44 wh=90x32 · gear=Disp:inNeed[需要],Color:isLess · rel→n7
- TextField `n6`  · data=text=3221----<autogen-end>---- · xy=186,44 wh=13x32 · gear=Disp:inNeed[需要] · rel→n7
- TextField `n7`  · text=110000000 · xy=198,44 wh=102x32 · gear=Disp:inNeed[需要] · rel→n0

---

## ButtonJump  `q97cy`

ctrl: `button`[up,down,over] `isUnlocked`[Yes,No] `inJump`[需要,不需要]
- Image `n0`  · xy=0,0 wh=366x64 · gear=Disp:button[up,down,over],Look:isUnlocked · rel→title
- RichTextField `title`  · data=text=12465----<autogen-end>---- · xy=6,8 wh=247x49 · gear=Size:inJump · rel→n0,
- Button `n3`  · xy=273,22 wh=80x23 · gear=Disp:isUnlocked[Yes],Disp2:inJump  · ctrl: `button`[up,down,over,selectedOver]
  - TextField `n3`  · data=text=1088----<autogen-end>---- · xy=5,-6 wh=48x32
  - Image `n4`  · xy=56,5 wh=18x14
- Image `n5`  · xy=293,19 wh=36x26 · gear=Disp:isUnlocked[No]
- Image `imgLine`  · xy=256,6 wh=2x52 · gear=Disp:inJump[需要]

---

## ButtonNeverToday  `q97c22`

ctrl: `button`[up,down,over,selectedOver]
- Image `n2`  · xy=0,0 wh=40x36
- Image `n3`  · xy=5,3 wh=42x30 · gear=Disp:button[down,selectedOver]

---

## ComGuideList  `8gxr25`

- List `GuideList`  → item: `ui://ayp5qba1q97cw`  · xy=-4,34 wh=319x371
- TextField `Tipstxt`  · data=text=12466----<autogen-end>---- · xy=58,313 wh=177x41
- Image `n38`  · xy=-3,0 wh=316x36
- TextField `n39`  · data=text=10307----<autogen-end>---- · xy=104,-1 wh=100x34

---

## ComJumpList  `8gxr26`

- Image `JumpBG`  · xy=0,35 wh=376x369 · grp=JumpGroup
- List `JumpList`  → item: `ui://ayp5qba1q97cy`  · xy=6,40 wh=366x301 · grp=JumpGroup
- Image `n19`  · xy=-1,0 wh=380x36 · grp=JumpGroup
- TextField `n20`  · data=text=10308----<autogen-end>---- · xy=138,0 wh=100x34 · grp=JumpGroup
- Group `JumpGroup`  · xy=-1,0 wh=380x404

---

## MainComponent  `q97cz`

ctrl: `FrameState`[Defeat,PreWar]
- Image `n47`  · xy=-200,-237 wh=1680x713 · rel→
- Image `MainBG`  · xy=-108,-50 wh=1496x820 · grp=n46
- Button `CloseButton`  · xy=1151,132 wh=50x50 · grp=n46 · gear=Disp:FrameState[Defeat]  · ctrl: `button`[up,down,over]
  - Image `n2`  · xy=0,0 wh=50x50
- Image `n43`  · xy=721,358 wh=32x26 · grp=n46
- Component `JumpBG`  · xy=754,182 wh=376x404 · grp=n46
  - Image `JumpBG`  · xy=0,35 wh=376x369 · grp=JumpGroup
  - List `JumpList`  → item: `ui://ayp5qba1q97cy`  · xy=6,40 wh=366x301 · grp=JumpGroup
  - Image `n19`  · xy=-1,0 wh=380x36 · grp=JumpGroup
  - TextField `n20`  · data=text=10308----<autogen-end>---- · xy=138,0 wh=100x34 · grp=JumpGroup
  - Group `JumpGroup`  · xy=-1,0 wh=380x404
- Component `GuideBG`  · xy=411,182 wh=309x376 · grp=n46
  - List `GuideList`  → item: `ui://ayp5qba1q97cw`  · xy=-4,34 wh=319x371
  - TextField `Tipstxt`  · data=text=12466----<autogen-end>---- · xy=58,313 wh=177x41
  - Image `n38`  · xy=-3,0 wh=316x36
  - TextField `n39`  · data=text=10307----<autogen-end>---- · xy=104,-1 wh=100x34
- Button `NeverTodayButton`  · xy=215,641 wh=40x40 · grp=n48  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=0,0 wh=40x40 · rel→n5,NeverTodayButton
  - Image `gou`  · xy=2,3 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,NeverTodayButton
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]
- Image `n51`  · xy=409,595 wh=694x30 · grp=n48
- TextField `NeverTodaytxt`  · data=text=10306----<autogen-end>---- · xy=254,644 wh=202x32 · grp=n48 · rel→NeverTodayButton
- TextField `n44`  · data=text=10305----<autogen-end>---- · xy=748,611 wh=544x29 · grp=n48 · rel→n51
- Button `AttackButton`  · xy=780,629 wh=246x58 · grp=n48  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=246x58 · rel→AttackButton
  - TextField `title`  · data=text=3409----<autogen-end>---- · xy=77,13 wh=92x32
- Button `CancelButton`  · xy=476,629 wh=246x58 · grp=n48  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=246x58
  - TextField `title`  · data=text=10304----<autogen-end>---- · xy=78,12 wh=92x32
- Group `n48`  · xy=215,595 wh=888x92 · grp=n46 · gear=Disp:FrameState[PreWar]
- Button `NeverTodayButtonDef`  · xy=204,640 wh=40x40 · grp=n59  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=0,0 wh=40x40 · rel→n5,NeverTodayButtonDef
  - Image `gou`  · xy=2,3 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,NeverTodayButtonDef
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]
- TextField `NeverTodaytxtDef`  · data=text=11144----<autogen-end>---- · xy=243,643 wh=290x32 · grp=n59 · rel→NeverTodayButtonDef
- Group `n59`  · xy=204,640 wh=329x40 · grp=n46 · gear=Disp:FrameState[Defeat]
- Group `n46`  · xy=-108,-50 wh=1496x820 · rel→
- extGLoader `Title`  · data=gearIcon=0-ui/cultivateguide/txt_sbnbjcs.png-ui/cultivategui… · icon=bav2t8sjlx4j1w9zrj2 · xy=445,155 wh=50x50 · gear=XY:FrameState,Icon:FrameState
- Image `n52`  · data=src=ui/cultivateguide/txt_djqs.png----<autogen-end>---- · xy=776,166 wh=612x62 · gear=Disp:FrameState[PreWar]
- Image `n53`  · data=src=ui/cultivateguide/txt_sbnbjcs.png----<autogen-end>---- · xy=420,105 wh=720x62 · gear=Disp:FrameState[Defeat]

---

## vi/ButtonAttack  `toke35`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=0,0 wh=246x58 · rel→
- TextField `title`  · data=text=3409----<autogen-end>---- · xy=33,13 wh=180x32

---

## vi/ButtonGuides  `toke33`

ctrl: `button`[up,down,over,selectedOver] `isLess`[满足,不满足] `isSelected`[选中,未选中] `inNeed`[需要,不需要]
- Image `n0`  · xy=4,4 wh=310x80 · gear=Disp:button[up,down,over,selectedOver]
- TextField `GuideName`  · data=text=8664----<autogen-end>---- · xy=15,10 wh=92x32 · rel→n0
- TextField `GuideScript`  · data=text=11419----<autogen-end>---- · xy=15,46 wh=44x29 · rel→n0
- Image `n1`  · xy=-1,-1 wh=320x92 · gear=Disp:isSelected[选中]
- TextField `n5`  · text=9999999 · xy=169,47 wh=90x32 · gear=Disp:inNeed[需要],Color:isLess · rel→n7
- TextField `n6`  · data=text=3221----<autogen-end>---- · xy=258,47 wh=12x29 · gear=Disp:inNeed[需要] · rel→n7
- TextField `n7`  · text=110 · xy=270,47 wh=30x29 · gear=Disp:inNeed[需要] · rel→n0

---

## vi/ButtonJump  `toke34`

ctrl: `button`[up,down,over] `isUnlocked`[Yes,No] `inJump`[需要,不需要]
- Image `n0`  · xy=0,0 wh=366x64 · gear=Disp:button[up,down,over],Look:isUnlocked · rel→title
- RichTextField `title`  · data=text=12465----<autogen-end>---- · xy=6,10 wh=247x44 · gear=Size:inJump · rel→n0,
- Button `n3`  · xy=273,22 wh=80x23 · gear=Disp:isUnlocked[Yes],Disp2:inJump · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - TextField `n3`  · data=text=1088----<autogen-end>---- · xy=5,-6 wh=48x32
  - Image `n4`  · xy=56,5 wh=18x14
- Image `n5`  · xy=293,19 wh=36x26 · gear=Disp:isUnlocked[No]
- Image `imgLine`  · xy=256,6 wh=2x52 · gear=Disp:inJump[需要] · rel→

---

## vi/ComGuideList  `toke2z`

- List `GuideList`  → item: `ui://ayp5qba1toke33`  · xy=-4,34 wh=319x371
- TextField `Tipstxt`  · data=text=12466----<autogen-end>---- · xy=58,313 wh=177x41
- Image `n38`  · xy=-3,0 wh=316x36
- TextField `n39`  · data=text=10307----<autogen-end>---- · xy=104,-1 wh=100x34

---

## vi/ComJumpList  `toke30`

- Image `JumpBG`  · xy=0,35 wh=376x369 · grp=JumpGroup
- List `JumpList`  → item: `ui://ayp5qba1toke34`  · xy=6,40 wh=366x301 · grp=JumpGroup
- Image `n19`  · xy=-1,0 wh=380x36 · grp=JumpGroup
- TextField `n20`  · data=text=10308----<autogen-end>---- · xy=138,0 wh=100x34 · grp=JumpGroup
- Group `JumpGroup`  · xy=-1,0 wh=380x404

---

## vi/MainComponent  `toke31`

ctrl: `FrameState`[Defeat,PreWar]
- Image `n47`  · xy=-200,-237 wh=1680x713 · rel→
- Image `MainBG`  · xy=-108,-50 wh=1496x820 · grp=n46
- Button `CloseButton`  · xy=1151,132 wh=50x50 · grp=n46 · gear=Disp:FrameState[Defeat]  · ctrl: `button`[up,down,over]
  - Image `n2`  · xy=0,0 wh=50x50
- Image `n43`  · xy=721,358 wh=32x26 · grp=n46
- Component `JumpBG`  · xy=754,182 wh=376x404 · grp=n46
  - Image `JumpBG`  · xy=0,35 wh=376x369 · grp=JumpGroup
  - List `JumpList`  → item: `ui://ayp5qba1q97cy`  · xy=6,40 wh=366x301 · grp=JumpGroup
  - Image `n19`  · xy=-1,0 wh=380x36 · grp=JumpGroup
  - TextField `n20`  · data=text=10308----<autogen-end>---- · xy=138,0 wh=100x34 · grp=JumpGroup
  - Group `JumpGroup`  · xy=-1,0 wh=380x404
- Component `GuideBG`  · xy=411,182 wh=309x376 · grp=n46
  - List `GuideList`  → item: `ui://ayp5qba1q97cw`  · xy=-4,34 wh=319x371
  - TextField `Tipstxt`  · data=text=12466----<autogen-end>---- · xy=58,313 wh=177x41
  - Image `n38`  · xy=-3,0 wh=316x36
  - TextField `n39`  · data=text=10307----<autogen-end>---- · xy=104,-1 wh=100x34
- Button `NeverTodayButton`  · xy=215,637 wh=40x40 · grp=n48  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=0,0 wh=40x40 · rel→n5,NeverTodayButton
  - Image `gou`  · xy=2,3 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,NeverTodayButton
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]
- Image `n51`  · xy=420,595 wh=694x30 · grp=n48
- TextField `NeverTodaytxt`  · data=text=10306----<autogen-end>---- · xy=253,628 wh=217x53 · grp=n48 · rel→NeverTodayButton
- TextField `n44`  · data=text=10305----<autogen-end>---- · xy=480,597 wh=544x29 · grp=n48
- Button `AttackButton`  · xy=780,629 wh=246x58 · grp=n48  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=246x58 · rel→AttackButton
  - TextField `title`  · data=text=3409----<autogen-end>---- · xy=33,13 wh=180x32
- Button `CancelButton`  · xy=476,629 wh=246x58 · grp=n48  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=246x58
  - TextField `title`  · data=text=10304----<autogen-end>---- · xy=78,12 wh=92x32
- Group `n48`  · xy=215,595 wh=899x92 · grp=n46 · gear=Disp:FrameState[PreWar]
- Button `NeverTodayButtonDef`  · xy=204,640 wh=40x40 · grp=n59  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=0,0 wh=40x40 · rel→n5,NeverTodayButtonDef
  - Image `gou`  · xy=2,3 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,NeverTodayButtonDef
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]
- TextField `NeverTodaytxtDef`  · data=text=11144----<autogen-end>---- · xy=243,643 wh=290x32 · grp=n59 · rel→NeverTodayButtonDef
- Group `n59`  · xy=204,640 wh=329x40 · grp=n46 · gear=Disp:FrameState[Defeat]
- Group `n46`  · xy=-108,-50 wh=1496x820 · rel→
- extGLoader `Title`  · data=gearIcon=0-ui/cultivateguide/txt_sbnbjcs.png-ui/cultivategui… · icon=bav2t8sjlx4j1w9zrj2 · xy=420,101 wh=50x50 · gear=XY:FrameState,Icon:FrameState
- Image `n52`  · data=src=ui/cultivateguide/txt_djqs.png----<autogen-end>---- · xy=470,114 wh=612x62 · gear=Disp:FrameState[PreWar]
- Image `n53`  · data=src=ui/cultivateguide/txt_sbnbjcs.png----<autogen-end>---- · xy=420,101 wh=720x62 · gear=Disp:FrameState[Defeat]

---

## vi/MainComponent  `toke32`

ctrl: `FrameState`[Defeat,PreWar]
- Image `n47`  · xy=-200,-237 wh=1680x713 · rel→
- Image `MainBG`  · xy=-108,-50 wh=1496x820 · grp=n46
- Button `CloseButton`  · xy=1151,132 wh=50x50 · grp=n46 · gear=Disp:FrameState[Defeat]  · ctrl: `button`[up,down,over]
  - Image `n2`  · xy=0,0 wh=50x50
- Image `n43`  · xy=721,358 wh=32x26 · grp=n46
- Component `JumpBG`  · xy=754,182 wh=376x404 · grp=n46
  - Image `JumpBG`  · xy=0,35 wh=376x369 · grp=JumpGroup
  - List `JumpList`  → item: `ui://ayp5qba1q97cy`  · xy=6,40 wh=366x301 · grp=JumpGroup
  - Image `n19`  · xy=-1,0 wh=380x36 · grp=JumpGroup
  - TextField `n20`  · data=text=10308----<autogen-end>---- · xy=138,0 wh=100x34 · grp=JumpGroup
  - Group `JumpGroup`  · xy=-1,0 wh=380x404
- Component `GuideBG`  · xy=411,182 wh=309x376 · grp=n46
  - List `GuideList`  → item: `ui://ayp5qba1q97cw`  · xy=-4,34 wh=319x371
  - TextField `Tipstxt`  · data=text=12466----<autogen-end>---- · xy=58,313 wh=177x41
  - Image `n38`  · xy=-3,0 wh=316x36
  - TextField `n39`  · data=text=10307----<autogen-end>---- · xy=104,-1 wh=100x34
- Button `NeverTodayButton`  · xy=215,637 wh=40x40 · grp=n48  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=0,0 wh=40x40 · rel→n5,NeverTodayButton
  - Image `gou`  · xy=2,3 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,NeverTodayButton
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]
- Image `n51`  · xy=420,595 wh=694x30 · grp=n48
- TextField `NeverTodaytxt`  · data=text=10306----<autogen-end>---- · xy=253,628 wh=217x53 · grp=n48 · rel→NeverTodayButton
- TextField `n44`  · data=text=10305----<autogen-end>---- · xy=480,597 wh=544x29 · grp=n48
- Button `AttackButton`  · xy=780,629 wh=246x58 · grp=n48  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=246x58 · rel→AttackButton
  - TextField `title`  · data=text=3409----<autogen-end>---- · xy=33,13 wh=180x32
- Button `CancelButton`  · xy=476,629 wh=246x58 · grp=n48  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=246x58
  - TextField `title`  · data=text=10304----<autogen-end>---- · xy=78,12 wh=92x32
- Group `n48`  · xy=215,595 wh=899x92 · grp=n46 · gear=Disp:FrameState[PreWar]
- Button `NeverTodayButtonDef`  · xy=204,640 wh=40x40 · grp=n59  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=0,0 wh=40x40 · rel→n5,NeverTodayButtonDef
  - Image `gou`  · xy=2,3 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,NeverTodayButtonDef
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]
- TextField `NeverTodaytxtDef`  · data=text=11144----<autogen-end>---- · xy=243,643 wh=290x32 · grp=n59 · rel→NeverTodayButtonDef
- Group `n59`  · xy=204,640 wh=329x40 · grp=n46 · gear=Disp:FrameState[Defeat]
- Group `n46`  · xy=-108,-50 wh=1496x820 · rel→
- extGLoader `Title`  · data=gearIcon=0-ui/cultivateguide/txt_sbnbjcs.png-ui/cultivategui… · icon=bav2t8sjlx4j1w9zrj2 · xy=420,101 wh=50x50 · gear=XY:FrameState,Icon:FrameState
- Image `n52`  · data=src=ui/cultivateguide/txt_djqs.png----<autogen-end>---- · xy=470,114 wh=612x62 · gear=Disp:FrameState[PreWar]
- Image `n53`  · data=src=ui/cultivateguide/txt_sbnbjcs.png----<autogen-end>---- · xy=420,101 wh=720x62 · gear=Disp:FrameState[Defeat]

---

