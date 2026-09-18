# Act1017Scene  `ejywtsdd`

## Assets

- **Atlas**: ``
- **Image**: `bg_bd_03`, `bg_black1`, `bg_jiaji`, `bg_jiaji2`, `bg_jindutiao_jineng(1)`, `bg_jineng_jindu_02(1)`, `bg_mjlx`, `bg_mjlx2`, `bg_nanme`, `btn_touxiang_zhanshou_00`, `btn_touxiang_zhanshou_hong`, `btn_touxiang_zhanshou_hong1`, `icon_buff_0`, `icon_buff_1`, `icon_buff_2`, `icon_buff_3`, `icon_type1`, `icon_type3`, `icon_type4`, `img_touxiang_qt`, `img_touxiang_zr`, `img_touxiang1`, `img_xz_lbx`, `jdt_1`, `jdt_2`, `jdt_bg`, `jdt_bg2`, `progress_black`, `progress_che0`

---

## BossInfo  `qkc9y2j`

ctrl: `SoldierType`[盾,弓,骑] `SkillWarning`[,] `FullAtk`[未上限,已上限] `clickOn`[否,是] `ShouJi`[否,是]
- ProgressBar `proHP`  · xy=-131,-57 wh=312x26
  - Image `n0`  · xy=0,-1 wh=313x28 · rel→proHP
  - Image `bar`  · xy=1,1 wh=310x24 · rel→proHP
- TextField `n23`  · text=123456/123456(100%) · xy=-60,-45 wh=168x26 · rel→proHP
- Image `n37`  · xy=-130,-81 wh=214x24
- Image `n36`  · xy=-175,-86 wh=72x62
- Image `n20`  · xy=-170,-80 wh=62x50
- Image `n35`  · xy=-173,-84 wh=70x58
- TextField `txtName`  · data=text=9175----<autogen-end>---- · xy=-109,-69 wh=89x32
- Image `n39`  · xy=-174,-83 wh=70x58 · gear=Disp:clickOn[是]
- Image `n38`  · xy=-182,-60 wh=44x44
- extGLoader `soldier`  · data=gearIcon=0,1,2-ui://hz0pqm7ntib0ipkfrb|ui://hz0pqm7ntib0ipkf… · icon=hz0pqm7ntib0ipkfrb · xy=-164,-42 wh=30x30 · gear=Icon:SoldierType
- ProgressBar `proSkillCd`  · xy=-103,-28 wh=264x15 · grp=n30  · ctrl: `State`[准备,读条]
  - Image `bg`  · xy=0,0 wh=264x8 · rel→proSkillCd
  - Image `bar`  · xy=1,1 wh=131x6 · rel→proSkillCd
  - TextField `txtSkillName`  · data=text=1630----<autogen-end>---- · xy=84,23 wh=84x29 · grp=n4
  - TextField `txtWait`  · data=text=12135----<autogen-end>---- · xy=175,23 wh=98x29 · grp=n4 · gear=Disp:State[准备]
  - Group `n4`  · xy=42,8 wh=182x29 · rel→proSkillCd
- Group `n30`  · xy=-103,-28 wh=264x15 · gear=Disp:SkillWarning[]
- List `listBuff`  → item: `ui://ejywtsddxyo5y21`  · xy=48,-82 wh=129x30
- Image `n32`  · xy=182,-55 wh=88x22 · grp=n34
- TextField `n33`  · data=text=9762----<autogen-end>---- · xy=189,-58 wh=76x26 · grp=n34
- Group `n34`  · xy=182,-58 wh=88x26 · gear=Disp:FullAtk[已上限]
- Component `comShouJi`  · xy=-183,-89 wh=88x76 · gear=Disp:ShouJi[是]  · ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
  - Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
  - Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
  - Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
  - Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
  - Group `groupShouji`  · xy=10,3 wh=68x69
- Graph `ClickArea`  · xy=-173,-82 wh=65x53

---

## ComBuff  `xyo5y21`

ctrl: `kind`[加攻（被动1）,加防（被动1）,加攻（被动2）,加防（被动2）,祝融加攻]
- extGLoader `n0`  · data=gearIcon=0,1,2,3,4-ui://ejywtsddvpjny2b|ui://ejywtsddvpjny2c… · icon=ejywtsddvpjny2b · xy=15,14 wh=40x40 · gear=Icon:kind
- TextField `txtCnt`  · text=22 · xy=23,20 wh=22x26 · gear=Disp:kind[加攻（被动2）,加防（被动2）]

---

## ComShouji  `zfpwy2r`

ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
- Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
- Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
- Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
- Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
- Group `groupShouji`  · xy=10,3 wh=68x69

---

## NpcIcon  `xyo5y22`

ctrl: `type`[Boss,精英怪,小怪] `SoldierType`[盾,弓,骑]
- extGLoader `iconNpc`  · data=gearIcon=0,1,2-ui://ejywtsddxyo5y29|ui://ejywtsddxyo5y28|ui:… · icon=ejywtsddxyo5y29 · xy=0,26 wh=68x62 · gear=Disp:type[Boss,精英怪,小怪,3],Icon:type
- extGLoader `soldier`  · data=gearIcon=1,2-ui://hz0pqm7nhdillm8a16|ui://hz0pqm7nhdillm8a18… · icon=hz0pqm7nhdillm8a15 · xy=-12,17 wh=24x24 · gear=Icon:SoldierType

---

## Progress_boss  `xyo5y1x`

- Image `n0`  · xy=0,-1 wh=313x28 · rel→
- Image `bar`  · xy=1,1 wh=310x24 · rel→

---

## Progress_Skill  `xyo5y20`

- Image `n0`  · xy=-3,-3 wh=155x21 · rel→
- Image `bar`  · xy=2,1 wh=144x13 · rel→

---

## ProgressBar_Skill  `bmc8y2n`

ctrl: `State`[准备,读条]
- Image `bg`  · xy=0,0 wh=226x8 · rel→
- Image `bar`  · xy=1,1 wh=224x6 · rel→
- TextField `txtSkillName`  · data=text=1630----<autogen-end>---- · xy=65,23 wh=84x29 · grp=n4
- TextField `txtWait`  · data=text=12135----<autogen-end>---- · xy=156,23 wh=98x29 · grp=n4 · gear=Disp:State[准备]
- Group `n4`  · xy=23,8 wh=182x29 · rel→

---

## RefreshTip  `mi4iy2z`

trans: `in`
- Image `n0`  · xy=-4,-104 wh=544x60 · grp=n3
- TextField `n1`  · data=text=10870----<autogen-end>---- · xy=-2,-118 wh=100x34 · grp=n3
- TextField `n2`  · data=text=10871----<autogen-end>---- · xy=-4,-92 wh=341x32 · grp=n3
- Image `n4`  · xy=-148,-119 wh=295x5 · grp=n3
- Group `n3`  · xy=-276,-135 wh=544x61 · rel→

---

## SpHeroHP  `vw4ky1o`

ctrl: `SoldierType`[盾,弓,骑] `SkillWarning`[,] `FullAtk`[未上限,已上限] `HeroHead`[1021（祝融）,2005（其他）] `clickOn`[否,是] `ShouJi`[否,是]
- ProgressBar `proHP`  · xy=-109,-57 wh=229x26
  - Image `n0`  · xy=0,-1 wh=230x28 · rel→proHP
  - Image `bar`  · xy=1,1 wh=227x24 · rel→proHP
- TextField `n23`  · text=123456/123456(100%) · xy=-60,-45 wh=168x26
- Image `n37`  · xy=-108,-81 wh=214x24
- Image `n36`  · xy=-153,-86 wh=72x62
- extGLoader `head`  · icon=ejywtsddqnfqy2l · xy=-148,-80 wh=63x50 · gear=Icon:HeroHead
- Image `n35`  · xy=-151,-84 wh=70x58
- Image `n40`  · xy=-148,-80 wh=62x51 · gear=Disp:clickOn[是]
- TextField `txtName`  · data=text=9175----<autogen-end>---- · xy=-87,-69 wh=89x32
- Image `n39`  · xy=-160,-60 wh=44x44
- extGLoader `soldier`  · data=gearIcon=0,1,2-ui://hz0pqm7ntib0ipkfrb|ui://hz0pqm7ntib0ipkf… · icon=hz0pqm7ntib0ipkfrb · xy=-143,-42 wh=30x30 · gear=Icon:SoldierType
- ProgressBar `proSkillCd`  · xy=-85,-25 wh=193x15 · grp=n30  · ctrl: `State`[准备,读条]
  - Image `bg`  · xy=0,0 wh=193x8 · rel→proSkillCd
  - Image `bar`  · xy=1,1 wh=96x6 · rel→proSkillCd
  - TextField `txtSkillName`  · data=text=1630----<autogen-end>---- · xy=48,23 wh=84x29 · grp=n4
  - TextField `txtWait`  · data=text=12135----<autogen-end>---- · xy=139,23 wh=98x29 · grp=n4 · gear=Disp:State[准备]
  - Group `n4`  · xy=6,8 wh=182x29 · rel→proSkillCd
- Group `n30`  · xy=-85,-25 wh=193x15 · gear=Disp:SkillWarning[]
- Image `n32`  · xy=124,-55 wh=88x22 · grp=n34
- TextField `n33`  · data=text=9762----<autogen-end>---- · xy=131,-58 wh=76x26 · grp=n34
- Group `n34`  · xy=124,-58 wh=88x26 · gear=Disp:FullAtk[已上限]
- Component `comShouJi`  · xy=-162,-89 wh=88x76 · gear=Disp:ShouJi[是]  · ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
  - Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
  - Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
  - Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
  - Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
  - Group `groupShouji`  · xy=10,3 wh=68x69
- Graph `ClickArea`  · xy=-150,-82 wh=65x53

---

## vi/BossInfo  `mox7y33`

ctrl: `SoldierType`[盾,弓,骑] `SkillWarning`[,] `FullAtk`[未上限,已上限] `clickOn`[否,是] `ShouJi`[否,是]
- ProgressBar `proHP`  · xy=-131,-57 wh=312x26
  - Image `n0`  · xy=0,-1 wh=313x28 · rel→proHP
  - Image `bar`  · xy=1,1 wh=310x24 · rel→proHP
- TextField `n23`  · text=123456/123456(100%) · xy=-60,-45 wh=168x26 · rel→proHP
- Image `n37`  · xy=-130,-81 wh=291x24
- Image `n36`  · xy=-175,-86 wh=72x62
- Image `n20`  · xy=-170,-80 wh=62x50
- Image `n35`  · xy=-173,-84 wh=70x58
- TextField `txtName`  · data=text=9175----<autogen-end>---- · xy=-106,-71 wh=84x29
- Image `n39`  · xy=-174,-83 wh=70x58 · gear=Disp:clickOn[是]
- Image `n38`  · xy=-182,-60 wh=44x44
- extGLoader `soldier`  · data=gearIcon=0,1,2-ui://hz0pqm7ntib0ipkfrb|ui://hz0pqm7ntib0ipkf… · icon=hz0pqm7ntib0ipkfrb · xy=-164,-42 wh=30x30 · gear=Icon:SoldierType
- ProgressBar `proSkillCd`  · xy=-103,-28 wh=264x15 · grp=n30  · ctrl: `State`[准备,读条]
  - Image `bg`  · xy=0,0 wh=264x8 · rel→proSkillCd
  - Image `bar`  · xy=1,1 wh=131x6 · rel→proSkillCd
  - TextField `txtSkillName`  · data=text=1630----<autogen-end>---- · xy=84,23 wh=84x29 · grp=n4
  - TextField `txtWait`  · data=text=12135----<autogen-end>---- · xy=175,23 wh=98x29 · grp=n4 · gear=Disp:State[准备]
  - Group `n4`  · xy=42,8 wh=182x29 · rel→proSkillCd
- Group `n30`  · xy=-103,-28 wh=264x15 · gear=Disp:SkillWarning[]
- List `listBuff`  → item: `ui://ejywtsddxyo5y21`  · xy=-3,-88 wh=129x30 · rel→txtName
- Image `n32`  · xy=182,-55 wh=88x22 · grp=n34
- TextField `n33`  · data=text=9762----<autogen-end>---- · xy=189,-58 wh=76x26 · grp=n34
- Group `n34`  · xy=182,-58 wh=88x26 · gear=Disp:FullAtk[已上限]
- Component `comShouJi`  · xy=-183,-89 wh=88x76 · gear=Disp:ShouJi[是]  · ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
  - Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
  - Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
  - Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
  - Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
  - Group `groupShouji`  · xy=10,3 wh=68x69
- Graph `ClickArea`  · xy=-173,-82 wh=65x53

---

