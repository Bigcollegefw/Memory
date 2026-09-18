# Mark  `7limaryj`

## Assets

- **Atlas**: ``
- **Image**: `bg_black`, `bg_buildset`, `bg_tip`, `bg_union_chengyuan`, `bg_union_fumengzhu`, `bg_union_mengzhu`, `btn_biaojixian`, `btn_biaojixian_hong`, `btn_biaojixian_huang`, `btn_biaojixian_lan`, `btn_biaojixian_lv`, `btn_chatu`, `btn_xinhao`, `btn_xinhao2`, `btn_xuanzhong`, `btn_zi`, `button_set`, `icon_bianji`, `icon_notice`, `img_bj`, `img_dp1`, `img_fs1`, `img_hw_tip`, `img_jg1`, `img_jinggao1`, `img_qw1`, `img_zb1`, `vi/bg_union_chengyuan`, `vi/bg_union_fumengzhu`, `vi/bg_union_mengzhu`

---

## ButtonEdit  `t0rc5o`

ctrl: `button`[up,down,selectedOver]
- Image `btnmini_00`  · xy=-1,-1 wh=48x48 · gear=Color:button
- Image `n4`  · xy=2,4 wh=40x40
- Image `n5`  · xy=14,15 wh=20x20

---

## ButtonSet  `bel75u`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=-2,-1 wh=54x54

---

## ButtonSig  `djk25m`

ctrl: `button`[up,down] `kind`[进攻,集合,撤退,危险]
- Component `comIcon`  · xy=50,35 wh=84x84  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
  - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
  - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
- TextField `n34`  · data=text=3252----gearText=1,2,3-text_6201|text_1043|text_12780-t… · text=进攻 · xy=50,75 wh=44x29 · gear=Text:kind

---

## ButtonTab  `djk25n`

ctrl: `button`[up,down] `Location`[0,45,90,135,180,225,270,315] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- Image `n4`  · xy=0,1 wh=149x105 · gear=Look:Location · rel→
- Image `n0`  · xy=0,0 wh=150x106 · gear=Disp:button[down],Look:Location · rel→
- Graph `effPoint1`  · data=uiEffect=12122 · xy=75,53 wh=0x0 · gear=Disp:button[down] · rel→
- Component `comSigIcon`  · xy=73,34 wh=84x84 · gear=XY:Location  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
  - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
  - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
- TextField `title`  · data=text=1321----<autogen-end>---- · xy=75,65 wh=0x0 · gear=XY:Location,Color:button,FontSz:area · rel→

---

## ComChat  `djk20`

ctrl: `area`[cn,zh,vi,th,en,kr,jp]
- Image `n11`  · xy=227,222 wh=454x444
- Component `n0`  · xy=226,60 wh=0x0
- Component `n1`  · xy=354,112 wh=0x0
- Component `n2`  · xy=396,228 wh=0x0
- Component `n3`  · xy=354,334 wh=0x0
- Component `n4`  · xy=226,379 wh=0x0
- Component `n5`  · xy=100,334 wh=0x0
- Component `n6`  · xy=53,228 wh=0x0 · gear=XY:area
- Component `n7`  · xy=98,112 wh=0x0
- Button `btnSet`  · xy=201,177 wh=50x50 · grp=n29  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=-2,-1 wh=54x54
- Image `n30`  · xy=138,216 wh=176x51 · grp=n29
- TextField `n13`  · data=text=9430----<autogen-end>---- · xy=228,250 wh=124x29 · grp=n29
- TextField `n14`  · xy=228,230 wh=42x29 · grp=n29
- Group `n29`  · xy=138,177 wh=176x90 · gear=XY:area

---

## ComPosition  `rimp66`

ctrl: `Rank`[盟主（1）,司马、主簿（2）,领军（3）,成员（4）]
- Image `n4`  · xy=4,2 wh=30x90 · gear=Disp:Rank[盟主（1）,6]
- Image `n5`  · xy=4,2 wh=30x90 · gear=Disp:Rank[司马、主簿（2）,7]
- Image `n6`  · xy=4,2 wh=30x90 · gear=Disp:Rank[领军（3）,成员（4）]
- TextField `txtTitle`  · data=text=2021----gearText=1,8,2-text_2464|text_5410|text_2539-te… · text=盟主 · xy=7,41 wh=29x48 · gear=Text:Rank

---

## ComSigIcon  `djk25k`

ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
- extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
- Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]

---

## SigScene  `rimp65`

ctrl: `icon`[进攻,集合,撤退,危险,防守,注意阵型,盾兵进攻,弓兵撤退]
trans: `in`
- extGLoader `line`  · data=gearIcon=0,1,2,3,4,7-ui://7limaryjpc8t5x|ui://7limaryjpc8t60… · icon=7limaryjpc8t5x · xy=-141,-383 wh=287x424 · grp=groupAll · gear=Icon:icon
- extGLoader `n0`  · data=gearIcon=0,1,2,3,4,5,7-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,-181 wh=60x60 · grp=groupAll · gear=Icon:icon
- TextField `n1`  · data=text=3252----<autogen-end>---- · xy=0,-233 wh=104x66 · grp=groupAll · gear=Disp:icon[进攻]
- TextField `n2`  · data=text=6201----<autogen-end>---- · xy=0,-233 wh=104x66 · grp=groupAll · gear=Disp:icon[集合]
- TextField `n3`  · data=text=1043----<autogen-end>---- · xy=0,-233 wh=104x66 · grp=groupAll · gear=Disp:icon[撤退]
- TextField `n4`  · data=text=12780----<autogen-end>---- · xy=0,-233 wh=104x66 · grp=groupAll · gear=Disp:icon[危险]
- TextField `n5`  · data=text=1365----<autogen-end>---- · xy=0,-233 wh=104x66 · grp=groupAll · gear=Disp:icon[防守]
- TextField `n6`  · data=text=13768----<autogen-end>---- · xy=0,-233 wh=204x66 · grp=groupAll · gear=Disp:icon[注意阵型]
- TextField `n7`  · data=text=13769----<autogen-end>---- · xy=0,-233 wh=204x66 · grp=groupAll · gear=Disp:icon[盾兵进攻]
- TextField `n8`  · data=text=13770----<autogen-end>---- · xy=0,-233 wh=204x66 · grp=groupAll · gear=Disp:icon[弓兵撤退]
- Graph `eff220023`  · data=uiEffect=220023 · xy=-5,-20 wh=0x0 · grp=groupAll · gear=Disp:icon[撤退,弓兵撤退]
- Graph `eff220024`  · data=uiEffect=220024 · xy=-5,-20 wh=0x0 · grp=groupAll · gear=Disp:icon[进攻,盾兵进攻]
- Graph `eff220025`  · data=uiEffect=220025 · xy=-5,-20 wh=0x0 · grp=groupAll · gear=Disp:icon[集合]
- Graph `eff220026`  · data=uiEffect=220026 · xy=-5,-20 wh=0x0 · grp=groupAll · gear=Disp:icon[危险]
- Graph `eff220034`  · data=uiEffect=220034 · xy=-5,-20 wh=0x0 · grp=groupAll · gear=Disp:icon[注意阵型]
- Graph `eff220035`  · data=uiEffect=220035 · xy=-5,-20 wh=0x0 · grp=groupAll · gear=Disp:icon[防守]
- Group `groupAll`  · xy=-141,-383 wh=287x424

---

## SigSceneTip  `djk25f`

ctrl: `icon`[进攻,集合,撤退,危险,防守,注意阵型,盾兵进攻,弓兵撤退] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in` `t1`
- Image `bg`  · xy=-195,-30 wh=391x58 · grp=n16 · rel→n18
- Component `comTouXiang`  · xy=-136,-23 wh=110x110 · grp=n17  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comTouXiang
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comTouXiang
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comTouXiang
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- Component `n9`  · xy=-165,-38 wh=40x80 · grp=n17  · ctrl: `Rank`[盟主（1）,司马、主簿（2）,领军（3）,成员（4）]
  - Image `n4`  · xy=4,2 wh=30x90 · gear=Disp:Rank[盟主（1）,6]
  - Image `n5`  · xy=4,2 wh=30x90 · gear=Disp:Rank[司马、主簿（2）,7]
  - Image `n6`  · xy=4,2 wh=30x90 · gear=Disp:Rank[领军（3）,成员（4）]
  - TextField `txtTitle`  · data=text=2021----gearText=1,8,2-text_2464|text_5410|text_2539-te… · text=盟主 · xy=7,41 wh=29x48 · gear=Text:Rank
- Group `n17`  · xy=-165,-38 wh=139x125 · grp=n16 · rel→txtMemberName
- RichTextField `txtMemberName`  · xy=-19,-1 wh=136x32 · grp=n18
- Image `imgHw`  · xy=64,-1 wh=30x48 · grp=n18
- extGLoader `n0`  · data=gearIcon=0,1,2,3,8,9,11-ui://7limaryjdjk25h|ui://7limaryjdjk… · icon=7limaryjdjk25h · xy=79,-20 wh=38x38 · grp=n18 · gear=Icon:icon
- TextField `n1`  · data=text=3252----gearText=1,2,3-text_6201|text_1043|text_12780-t… · text=进攻 · xy=117,0 wh=48x32 · grp=n18 · gear=Text:icon
- Group `n18`  · xy=-87,-25 wh=252x48 · grp=n16 · rel→
- Group `n16`  · xy=-195,-38 wh=391x125
- Graph `ClickArea`  · xy=-173,-29 wh=346x58 · rel→bg

---

## SigSettings  `djk25d`

ctrl: `input`[未修改,已修改]
- Label `n9`  · data=title=9432----<autogen-end>---- · title=战场信号设置 · xy=-85,-56 wh=1280x720 · rel→  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→n9
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→n9
  - TextField `title`  · text=战场信号设置 · xy=547,62 wh=184x42 · rel→n9
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→n9  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→n9  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→n9
- Image `n42`  · xy=25,69 wh=1060x40
- Image `n43`  · xy=263,348 wh=454x444 · grp=n25
- Button `btn0`  · xy=186,132 wh=150x106 · grp=n25  · ctrl: `button`[up,down] `Location`[0,45,90,135,180,225,270,315] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n4`  · xy=0,1 wh=149x105 · gear=Look:Location · rel→btn0
  - Image `n0`  · xy=0,0 wh=150x106 · gear=Disp:button[down],Look:Location · rel→btn0
  - Graph `effPoint1`  · data=uiEffect=12122 · xy=75,53 wh=0x0 · gear=Disp:button[down] · rel→btn0
  - Component `comSigIcon`  · xy=73,34 wh=84x84 · gear=XY:Location  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
    - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
    - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
  - TextField `title`  · data=text=1321----<autogen-end>---- · xy=75,65 wh=0x0 · gear=XY:Location,Color:button,FontSz:area · rel→btn0
- Button `btn1`  · xy=304,179 wh=150x106 · grp=n25  · ctrl: `button`[up,down] `Location`[0,45,90,135,180,225,270,315] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n4`  · xy=0,1 wh=149x105 · gear=Look:Location · rel→btn1
  - Image `n0`  · xy=0,0 wh=150x106 · gear=Disp:button[down],Look:Location · rel→btn1
  - Graph `effPoint1`  · data=uiEffect=12122 · xy=75,53 wh=0x0 · gear=Disp:button[down] · rel→btn1
  - Component `comSigIcon`  · xy=78,37 wh=84x84 · gear=XY:Location  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
    - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
    - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
  - TextField `title`  · data=text=1321----<autogen-end>---- · xy=79,64 wh=0x0 · gear=XY:Location,Color:button,FontSz:area · rel→btn1
- Button `btn2`  · xy=351,295 wh=150x106 · grp=n25  · ctrl: `button`[up,down] `Location`[0,45,90,135,180,225,270,315] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n4`  · xy=0,1 wh=149x105 · gear=Look:Location · rel→btn2
  - Image `n0`  · xy=0,0 wh=150x106 · gear=Disp:button[down],Look:Location · rel→btn2
  - Graph `effPoint1`  · data=uiEffect=12122 · xy=75,53 wh=0x0 · gear=Disp:button[down] · rel→btn2
  - Component `comSigIcon`  · xy=78,42 wh=84x84 · gear=XY:Location  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
    - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
    - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
  - TextField `title`  · data=text=1321----<autogen-end>---- · xy=78,67 wh=0x0 · gear=XY:Location,Color:button,FontSz:area · rel→btn2
- Button `btn3`  · xy=304,410 wh=150x106 · grp=n25  · ctrl: `button`[up,down] `Location`[0,45,90,135,180,225,270,315] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n4`  · xy=0,1 wh=149x105 · gear=Look:Location · rel→btn3
  - Image `n0`  · xy=0,0 wh=150x106 · gear=Disp:button[down],Look:Location · rel→btn3
  - Graph `effPoint1`  · data=uiEffect=12122 · xy=75,53 wh=0x0 · gear=Disp:button[down] · rel→btn3
  - Component `comSigIcon`  · xy=73,45 wh=84x84 · gear=XY:Location  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
    - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
    - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
  - TextField `title`  · data=text=1321----<autogen-end>---- · xy=75,71 wh=0x0 · gear=XY:Location,Color:button,FontSz:area · rel→btn3
- Button `btn4`  · xy=186,459 wh=150x106 · grp=n25  · ctrl: `button`[up,down] `Location`[0,45,90,135,180,225,270,315] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n4`  · xy=0,1 wh=149x105 · gear=Look:Location · rel→btn4
  - Image `n0`  · xy=0,0 wh=150x106 · gear=Disp:button[down],Look:Location · rel→btn4
  - Graph `effPoint1`  · data=uiEffect=12122 · xy=75,53 wh=0x0 · gear=Disp:button[down] · rel→btn4
  - Component `comSigIcon`  · xy=73,45 wh=84x84 · gear=XY:Location  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
    - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
    - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
  - TextField `title`  · data=text=1321----<autogen-end>---- · xy=74,71 wh=0x0 · gear=XY:Location,Color:button,FontSz:area · rel→btn4
- Button `btn5`  · xy=72,410 wh=150x106 · grp=n25  · ctrl: `button`[up,down] `Location`[0,45,90,135,180,225,270,315] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n4`  · xy=0,1 wh=149x105 · gear=Look:Location · rel→btn5
  - Image `n0`  · xy=0,0 wh=150x106 · gear=Disp:button[down],Look:Location · rel→btn5
  - Graph `effPoint1`  · data=uiEffect=12122 · xy=75,53 wh=0x0 · gear=Disp:button[down] · rel→btn5
  - Component `comSigIcon`  · xy=74,42 wh=84x84 · gear=XY:Location  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
    - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
    - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
  - TextField `title`  · data=text=1321----<autogen-end>---- · xy=74,69 wh=0x0 · gear=XY:Location,Color:button,FontSz:area · rel→btn5
- Button `btn6`  · xy=24,295 wh=150x106 · grp=n25  · ctrl: `button`[up,down] `Location`[0,45,90,135,180,225,270,315] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n4`  · xy=0,1 wh=149x105 · gear=Look:Location · rel→btn6
  - Image `n0`  · xy=0,0 wh=150x106 · gear=Disp:button[down],Look:Location · rel→btn6
  - Graph `effPoint1`  · data=uiEffect=12122 · xy=75,53 wh=0x0 · gear=Disp:button[down] · rel→btn6
  - Component `comSigIcon`  · xy=71,41 wh=84x84 · gear=XY:Location  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
    - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
    - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
  - TextField `title`  · data=text=1321----<autogen-end>---- · xy=71,67 wh=0x0 · gear=XY:Location,Color:button,FontSz:area · rel→btn6
- Button `btn7`  · xy=72,179 wh=150x106 · grp=n25  · ctrl: `button`[up,down] `Location`[0,45,90,135,180,225,270,315] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n4`  · xy=0,1 wh=149x105 · gear=Look:Location · rel→btn7
  - Image `n0`  · xy=0,0 wh=150x106 · gear=Disp:button[down],Look:Location · rel→btn7
  - Graph `effPoint1`  · data=uiEffect=12122 · xy=75,53 wh=0x0 · gear=Disp:button[down] · rel→btn7
  - Component `comSigIcon`  · xy=64,37 wh=84x84 · gear=XY:Location  · ctrl: `icon`[进攻,集合,撤退,危险,防守,警告] `Sel`[未选中,选中]
    - extGLoader `n0`  · data=gearIcon=0,1,2,3,12,13-ui://7limaryjdjk25h|ui://7limaryjdjk2… · icon=7limaryjdjk25h · xy=0,0 wh=84x84 · gear=Icon:icon
    - Image `n3`  · xy=-32,-32 wh=108x108 · gear=Disp:Sel[选中]
  - TextField `title`  · data=text=1321----<autogen-end>---- · xy=64,64 wh=0x0 · gear=XY:Location,Color:button,FontSz:area · rel→btn7
- TextField `txtMarkIcon`  · data=text=9433----<autogen-end>---- · xy=539,143 wh=92x32 · grp=n25
- Graph `n39`  · xy=538,163 wh=523x230 · grp=groupIcon
- List `listIcon`  → item: `ui://7limaryjdjk25k`  · xy=547,168 wh=506x221 · grp=groupIcon
- Group `groupIcon`  · xy=538,163 wh=523x230 · grp=n25
- TextField `txtMark`  · data=text=9434----<autogen-end>---- · xy=539,419 wh=92x32 · grp=n25
- Image `bgMark`  · xy=538,435 wh=525x40 · grp=n25
- TextInput `txtMarkInput`  · data=prompt=9436----<autogen-end>---- · xy=541,457 wh=368x34 · grp=n25
- Button `btnCancel`  · data=title=9437----<autogen-end>---- · title=取消保存 · xy=536,497 wh=238x68 · grp=n33  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=238x68 · gear=Disp:button[disabled] · rel→btnCancel
  - Image `btn_blue_00`  · xy=0,0 wh=238x68 · gear=Disp:button[up,down] · rel→btnCancel
  - TextField `title`  · text=取消保存 · xy=74,14 wh=88x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Button `btnConfirm`  · data=title=1192----<autogen-end>---- · title=保存 · xy=828,497 wh=238x68 · grp=n33  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnConfirm
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnConfirm
  - TextField `title`  · text=保存 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnConfirm
- Group `n33`  · xy=536,497 wh=530x68 · grp=n25 · gear=Disp:input[已修改]
- TextField `n34`  · data=text=9435----<autogen-end>---- · xy=812,518 wh=432x29 · grp=n25 · gear=Disp:input[未修改]
- Button `btnEdit`  · xy=1014,431 wh=46x46 · grp=n25 · gear=Disp:input[未修改]  · ctrl: `button`[up,down,selectedOver]
  - Image `btnmini_00`  · xy=-1,-1 wh=48x48 · gear=Color:button
  - Image `n4`  · xy=2,4 wh=40x40
  - Image `n5`  · xy=14,15 wh=20x20
- Group `n25`  · xy=24,126 wh=1042x444 · rel→
- TextField `n37`  · xy=170,74 wh=769x29

---

## vi/ComPosition  `skk46i`

ctrl: `Rank`[盟主（1）,司马、主簿（2）,领军（3）,成员（4）]
- Image `n4`  · xy=0,0 wh=90x30 · gear=Disp:Rank[盟主（1）,6] · rel→txtTitle
- Image `n5`  · xy=0,0 wh=90x30 · gear=Disp:Rank[司马、主簿（2）,7] · rel→txtTitle
- Image `n6`  · xy=0,0 wh=90x30 · gear=Disp:Rank[领军（3）,成员（4）] · rel→txtTitle
- TextField `txtTitle`  · data=text=2021----gearText=1,8,2-text_2464|text_5410|text_2539-te… · text=盟主盟1 · xy=4,15 wh=72x29 · gear=Text:Rank

---

