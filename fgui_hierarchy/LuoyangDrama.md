# LuoyangDrama  `l1anw741`

## Assets

- **Atlas**: ``, ``, ``
- **Image**: `bg`, `bg_040`, `bg_baibo`, `bg_daojishi`, `bg_luoyang`, `bg_map`, `bg_rwlb_1`, `bg_talk_xs`, `icon_gantan`, `icon_txt_zx`, `img_caocao`, `img_hw`, `img_jian_00`, `img_jian_01`, `img_jian_02`, `img_jian_03`, `img_shiye`, `img_shiye1`, `img_shiye2`, `img_shiye3`, `img_shiye5`, `img_shiyea`, `img_shiyeb`, `img_sun`, `img_sunjian`, `img_yuanshaon`

---

## ButtonDownload  `r9l0lm89qh`

ctrl: `button`[up,down,over,selectedOver]
- extGLoader `imgIcon`  · icon=hz0pqm7njgl3ipkfn8 · xy=40,39 wh=60x60
- Component `comRedPoint`  · xy=60,20 wh=0x0
- Image `bgTitle`  · xy=14,50 wh=52x24
- TextField `txtSpeed`  · text=2.5M/S · xy=41,61 wh=62x29

---

## CastleProgress  `nenclm89q6`

ctrl: `relation`[联盟,同盟,敌对,中立] `State`[占领中,占领中断]
- Image `Bg_Wanglou`  · xy=-72,-124 wh=143x40
- ProgressBar `progressTime`  · xy=-68,-90 wh=136x6
  - Graph `n0`  · xy=0,0 wh=136x6 · rel→progressTime
  - Graph `bar`  · xy=1,1 wh=58x4 · rel→progressTime
- TextField `labelTips`  · data=text=5834----<autogen-end>---- · xy=0,-105 wh=148x26 · gear=Disp:State[占领中断],Color:relation
- TextField `txtUnion`  · data=text=1967----<autogen-end>---- · xy=0,-134 wh=84x29 · gear=Disp:relation[同盟,敌对],Color:relation
- TextField `labelBuild`  · data=text=5832----<autogen-end>---- · xy=-5,-105 wh=64x29 · gear=Disp:State[占领中,1],Color:relation
- TextField `txtBuildTime`  · xy=-1,-105 wh=68x29 · gear=Disp:State[占领中,1],Color:relation

---

## CityGuidePreview  `m5883e`

ctrl: `Txt`[第一句,第二句,第三句] `ifShow`[无,,,,]
- Image `imgBg`  · xy=-170,-120 wh=1620x960 · rel→
- Graph `effCould`  · xy=659,443 wh=0x0
- Component `n79`  · xy=35,193 wh=564x342 · grp=n83 · gear=Disp:ifShow[,,,],Disp2:Txt  · ctrl: `ifShow`[是,否]
  - Image `n1`  · xy=176,179 wh=352x246 · gear=Disp:ifShow[是]
  - Image `n0`  · xy=21,-29 wh=239x278
- Component `n80`  · xy=31,-46 wh=564x342 · grp=n83 · gear=Disp:ifShow[,,],Disp2:Txt  · ctrl: `ifShow`[是,否]
  - Image `n2`  · xy=345,146 wh=216x174 · gear=Disp:ifShow[是]
  - Image `n3`  · xy=288,79 wh=166x188
- Component `n81`  · xy=693,77 wh=456x319 · grp=n83 · gear=Disp:ifShow[,],Disp2:Txt  · ctrl: `ifShow`[是,否]
  - Image `n3`  · xy=393,170 wh=390x212 · gear=Disp:ifShow[是]
  - Image `n2`  · xy=203,28 wh=266x263
- Component `n82`  · xy=669,355 wh=564x342 · grp=n83 · gear=Disp:ifShow[],Disp2:Txt  · ctrl: `ifShow`[是,否]
  - Image `n3`  · xy=308,209 wh=302x196 · gear=Disp:ifShow[是]
  - Image `n4`  · xy=191,-1 wh=179x220
- Group `n83`  · xy=31,-46 wh=1202x744 · rel→
- Graph `eff`  · xy=668,358 wh=0x0 · rel→
- TextField `txt`  · data=text=7258----gearText=0,1,2-text_7258|text_7259|text_7260---… · text=东汉末年，董卓专权乱政，激天下共愤。群雄以讨董为名，投洛阳而… · xy=92,597 wh=1096x85 · grp=groupAccount · gear=Text:Txt
- Group `groupAccount`  · xy=92,597 wh=1096x85 · rel→
- Graph `effPoint`  · xy=640,320 wh=0x0 · rel→

---

## ComCaocao  `sfki3u`

ctrl: `ifShow`[是,否]
trans: `in2` `in1`
- Image `n1`  · xy=176,179 wh=352x246 · gear=Disp:ifShow[是]
- Image `n0`  · xy=21,-29 wh=239x278

---

## ComKongzhou  `sfki3w`

ctrl: `ifShow`[是,否]
trans: `in2` `in1`
- Image `n2`  · xy=345,146 wh=216x174 · gear=Disp:ifShow[是]
- Image `n3`  · xy=288,79 wh=166x188

---

## ComMovie  `m5883d`

- Graph `n0`  · xy=-155,-59 wh=1580x120 · rel→
- Graph `n2`  · xy=-164,657 wh=1580x120 · rel→

---

## ComPrePress  `sfkilm89om`

trans: `in` `out`
- Image `imgBg`  · xy=-161,-120 wh=1620x960 · rel→
- Graph `graphTxt`  · xy=658,358 wh=1280x720 · rel→
- Graph `graphBg`  · xy=651,362 wh=1280x720 · rel→

---

## ComPress  `gsxm3h`

trans: `out` `in`
- Image `imgBg`  · xy=-170,-120 wh=1620x960 · rel→
- Image `imgHw`  · xy=0,300 wh=420x420 · rel→
- Graph `graphSun`  · xy=0,-30 wh=1280x720 · rel→
- Graph `graphBottom`  · xy=639,358 wh=1280x720 · rel→
- Graph `graphSmog`  · xy=651,971 wh=1280x720 · rel→
- Graph `graphTxt`  · xy=640,360 wh=0x0 · rel→
- Graph `effbg`  · data=uiEffect=3124 · xy=640,360 wh=0x0 · rel→
- Graph `effcgTxt03`  · data=uiEffect=308503 · xy=1116,440 wh=0x0 · rel→
- Graph `effcgTxt04`  · data=uiEffect=308504 · xy=1116,440 wh=0x0 · rel→
- Graph `effnew`  · data=uiEffect=3124 · xy=1268,725 wh=0x0 · rel→

---

## ComPz  `m15ulm89qo`

ctrl: `area`[cn,zh,vi,th,en,kr,jp]
trans: `inout`
- Image `n0`  · xy=-100,-206 wh=441x440
- Image `n5`  · xy=76,-69 wh=86x85
- Image `n4`  · xy=-164,3 wh=543x43
- TextField `n3`  · data=text=8331----<autogen-end>---- · xy=19,6 wh=220x34 · gear=Size:area
- Image `n6`  · xy=101,-51 wh=36x45
- Image `n7`  · xy=-62,21 wh=380x9
- Image `n8`  · xy=257,21 wh=61x9
- Image `n9`  · xy=-62,22 wh=61x8
- Graph `effPoint`  · xy=120,0 wh=0x0

---

## ComSunjian  `sfki3v`

ctrl: `ifShow`[是,否]
trans: `in2` `in1`
- Image `n3`  · xy=393,170 wh=390x212 · gear=Disp:ifShow[是]
- Image `n2`  · xy=203,28 wh=266x263

---

## ComTask  `m15ulm89qn`

ctrl: `ChapterStatus`[进行中,已完成]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=240x100 · gear=Disp:ChapterStatus[进行中,已完成]
- Image `n41`  · xy=3,3 wh=134x32 · grp=group
- Image `btnTask`  · xy=10,9 wh=28x22 · grp=group
- TextField `txtChapter`  · data=text=8341----<autogen-end>---- · xy=43,4 wh=44x29 · grp=group
- Group `group`  · xy=3,3 wh=134x32
- List `listTask`  → item: `ui://l1anw741m15ulm89qk`  · xy=1,42 wh=237x50

---

## ComTaskItem  `m15ulm89qk`

ctrl: `c1`[进行中,已完成]
trans: `in`
- Graph `n0`  · xy=0,0 wh=248x50
- TextField `txtName`  · data=text=8332----<autogen-end>---- · xy=18,-1 wh=174x50
- Image `n4`  · data=src=ui/newguide/icon_wanc.png----<autogen-end>---- · xy=218,25 wh=57x29 · gear=Disp:c1[已完成] · rel→

---

## ComTowerDialog  `wrhjlm89qb`

- Image `imgFrame`  · xy=0,0 wh=266x61 · rel→txtInfo
- TextField `txtInfo`  · data=text=12956----<autogen-end>---- · xy=15,14 wh=238x32

---

## ComYuanshao  `sfki3x`

ctrl: `ifShow`[是,否]
trans: `in2` `in1`
- Image `n3`  · xy=308,209 wh=302x196 · gear=Disp:ifShow[是]
- Image `n4`  · xy=191,-1 wh=179x220

---

## DownloadUI  `r9l0lm89qg`

- Button `n0`  · xy=1192,6 wh=80x80 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `imgIcon`  · icon=hz0pqm7njgl3ipkfn8 · xy=40,39 wh=60x60
  - Component `comRedPoint`  · xy=60,20 wh=0x0
  - Image `bgTitle`  · xy=14,50 wh=52x24
  - TextField `txtSpeed`  · text=2.5M/S · xy=41,61 wh=62x29

---

## en/TxttipsTS  `o5w4lm89r2`

ctrl: `zhiyin`[击败守械军,器械打兵,开烽火台视野,集合部曲,指引进入洛阳]
- Image `n4`  · xy=663,329 wh=315x61 · gear=XY:zhiyin,Size:zhiyin · rel→n5
- TextField `n5`  · data=text=7811----gearText=5,0,1,2,3-text_8521|text_7813|text_781… · text=消灭守军，夺取战斗器械。 · xy=672,345 wh=294x34 · gear=Disp:zhiyin[击败守械军,器械打兵,开烽火台视野,集合部曲,指引进入洛阳],XY:zhiyin,Size:zhiyin,Text:zhiyin

---

## gantan  `s0kflm89qe`

trans: `t0`
- Image `n0`  · xy=26,55 wh=53x110
- Image `n4`  · xy=26,55 wh=53x110

---

## MainLY  `m15ulm89qi`

ctrl: `Stage`[开始,击败守械兵,使用器械,占领烽火台,援救公孙瓒,带人撤离] `tower`[隐藏,显示]
trans: `begin` `switch`
- Component `comTask`  · xy=28,132 wh=240x105 · gear=Disp:Stage[击败守械兵,使用器械,占领烽火台,援救公孙瓒,带人撤离]  · ctrl: `ChapterStatus`[进行中,已完成]
  - Image `bgTaskbar`  · xy=0,0 wh=240x100 · gear=Disp:ChapterStatus[进行中,已完成]
  - Image `n41`  · xy=3,3 wh=134x32 · grp=group
  - Image `btnTask`  · xy=10,9 wh=28x22 · grp=group
  - TextField `txtChapter`  · data=text=8341----<autogen-end>---- · xy=43,4 wh=44x29 · grp=group
  - Group `group`  · xy=3,3 wh=134x32
  - List `listTask`  → item: `ui://l1anw741m15ulm89qk`  · xy=1,42 wh=237x50
- Component `n29`  · xy=514,332 wh=248x50 · gear=Disp:tower[显示] · rel→  · ctrl: `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n0`  · xy=-100,-206 wh=441x440
  - Image `n5`  · xy=76,-69 wh=86x85
  - Image `n4`  · xy=-164,3 wh=543x43
  - TextField `n3`  · data=text=8331----<autogen-end>---- · xy=19,6 wh=220x34 · gear=Size:area
  - Image `n6`  · xy=101,-51 wh=36x45
  - Image `n7`  · xy=-62,21 wh=380x9
  - Image `n8`  · xy=257,21 wh=61x9
  - Image `n9`  · xy=-62,22 wh=61x8
  - Graph `effPoint`  · xy=120,0 wh=0x0

---

## TxttipsTS  `cg0rlm89qa`

ctrl: `zhiyin`[击败守械军,器械打兵,开烽火台视野,集合部曲,指引进入洛阳]
- Image `n4`  · xy=663,329 wh=315x61 · gear=XY:zhiyin,Size:zhiyin · rel→n5
- TextField `n5`  · data=text=7811----gearText=5,0,1,2,3-text_8521|text_7813|text_781… · text=消灭守军，夺取战斗器械。 · xy=672,345 wh=294x34 · gear=Disp:zhiyin[击败守械军,器械打兵,开烽火台视野,集合部曲,指引进入洛阳],XY:zhiyin,Size:zhiyin,Text:zhiyin

---

## vi/TxttipsTS  `pv17lm89r3`

ctrl: `zhiyin`[击败守械军,器械打兵,开烽火台视野,集合部曲,指引进入洛阳]
- Image `n4`  · xy=663,329 wh=315x61 · gear=XY:zhiyin,Size:zhiyin · rel→n5
- TextField `n5`  · data=text=7811----gearText=5,0,1,2,3-text_8521|text_7813|text_781… · text=消灭守军，夺取战斗器械。 · xy=672,345 wh=294x34 · gear=Disp:zhiyin[击败守械军,器械打兵,开烽火台视野,集合部曲,指引进入洛阳],XY:zhiyin,Size:zhiyin,Text:zhiyin

---

## VideoPlay  `slf4lm89r0`

ctrl: `Skip`[隐藏,显示]
- Graph `n3`  · xy=643,360 wh=1580x960 · rel→
- extGLoader `imgBg`  · xy=0,0 wh=1280x720 · rel→
- Button `btnSkip`  · data=title=6706----<autogen-end>---- · title=跳过 · xy=1132,19 wh=100x42 · gear=Disp:Skip[显示] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n5`  · data=src=ui/cgdialogue/btn_skip.png----<autogen-end>---- · xy=0,0 wh=98x42
- Graph `effcgTxt2`  · xy=653,200 wh=0x0 · rel→

---

