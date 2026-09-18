# InnerEditor  `iqmd8my6`

## Black  `r09t3`

ctrl: `node`[armyIdx,force,tower,boss] `chosen`[显示,隐藏] `toPos`[显示,隐藏]
- Graph `n47`  · xy=9,564 wh=1265x146 · rel→,n52
- Button `btnQuit`  · data=title=1747----<autogen-end>---- · title=退出 · xy=2,4 wh=238x68 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnQuit
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnQuit
  - TextField `title`  · text=退出 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnQuit
- Graph `n48`  · xy=10,72 wh=221x169 · grp=n17
- TextField `n20`  · text=offz: · xy=12,154 wh=11x34 · grp=n17
- TextInput `scaleZ`  · text=123 · xy=27,155 wh=151x34 · grp=n17 · rel→n20
- TextInput `scaleX`  · text=123 · xy=27,107 wh=151x34 · grp=n17 · rel→n22
- TextField `n22`  · text=offx: · xy=12,106 wh=11x34 · grp=n17
- TextField `n38`  · text=idx: · xy=12,202 wh=16x34 · grp=n17
- Button `btnReplace`  · data=title=3404----<autogen-end>---- · title=替换 · xy=123,54 wh=130x68 · grp=n17 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=130x68 · gear=Disp:Button[disable] · rel→btnReplace
  - Image `btn_yellow_00`  · xy=0,0 wh=130x68 · gear=Disp:Button[up,down] · rel→btnReplace
  - TextField `title`  · text=替换 · xy=65,34 wh=100x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=117,12 wh=0x0 · rel→btnReplace
- TextInput `inputIdx`  · text=123 · xy=27,202 wh=151x34 · grp=n17 · rel→n20
- TextField `n49`  · data=text=12765----<autogen-end>---- · xy=13,73 wh=100x34 · grp=n17
- Group `n17`  · xy=10,54 wh=243x187 · gear=Disp:chosen[显示]
- Graph `n50`  · xy=10,255 wh=221x169 · grp=n46
- TextField `n400`  · data=text=12766----<autogen-end>---- · xy=12,259 wh=100x34 · grp=n46
- TextInput `toOffX`  · text=123 · xy=47,294 wh=120x34 · grp=n46 · rel→n44
- TextInput `toOffZ`  · text=123 · xy=46,343 wh=120x34 · grp=n46 · rel→n41
- TextField `n41`  · text=to_offz: · xy=12,343 wh=30x34 · grp=n46
- TextField `n44`  · text=to_offx: · xy=12,295 wh=30x34 · grp=n46
- Button `btnToReplace`  · data=title=3404----<autogen-end>---- · title=替换 · xy=123,240 wh=130x68 · grp=n46 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=130x68 · gear=Disp:Button[disable] · rel→btnToReplace
  - Image `btn_yellow_00`  · xy=0,0 wh=130x68 · gear=Disp:Button[up,down] · rel→btnToReplace
  - TextField `title`  · text=替换 · xy=65,34 wh=100x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=117,12 wh=0x0 · rel→btnToReplace
- Group `n46`  · xy=10,240 wh=243x184 · gear=Disp:toPos[显示]
- Button `btnMake`  · title=生成 · xy=1038,4 wh=238x68 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnMake
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnMake
  - TextField `title`  · text=生成 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnMake
- Button `btnArmyIdx`  · title=armyIdx · xy=1039,256 wh=238x68 · grp=n52  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→btnArmyIdx
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→btnArmyIdx
  - TextField `title`  · text=armyIdx · xy=0,0 wh=238x68 · rel→btnArmyIdx
- Button `btnLayout`  · title=forceLayout · xy=1039,336 wh=238x68 · grp=n52  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→btnLayout
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→btnLayout
  - TextField `title`  · text=forceLayout · xy=0,0 wh=238x68 · rel→btnLayout
- Button `btnTower`  · title=towerLayout · xy=1039,414 wh=238x68 · grp=n52  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→btnTower
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→btnTower
  - TextField `title`  · text=towerLayout · xy=0,0 wh=238x68 · rel→btnTower
- Button `btnBoss`  · title=bossLayout · xy=1038,492 wh=238x68 · grp=n52  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→btnBoss
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→btnBoss
  - TextField `title`  · text=bossLayout · xy=0,0 wh=238x68 · rel→btnBoss
- Group `n52`  · xy=1038,256 wh=239x304 · rel→
- TextInput `armyIdxInput`  · data=text=3792----<autogen-end>---- · xy=1137,567 wh=133x44 · grp=n53 · gear=Disp:node[armyIdx]
- TextInput `layoutInput`  · text=123 · xy=15,567 wh=1255x138 · grp=n53 · gear=Disp:node[force,4] · rel→
- TextInput `towerInput`  · text=123 · xy=15,567 wh=1255x138 · grp=n53 · gear=Disp:node[tower] · rel→
- TextInput `bossInput`  · text=123 · xy=15,567 wh=1255x138 · grp=n53 · gear=Disp:node[boss] · rel→
- Group `n53`  · xy=15,567 wh=1255x138 · rel→n47
- Button `btnPatrol`  · title=编辑巡逻 · xy=1038,81 wh=238x68 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnPatrol
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnPatrol
  - TextField `title`  · text=编辑巡逻 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnPatrol

---

## BlackPatrol  `is3d4`

ctrl: `node`[armyIdx,force,tower,boss,patrol] `chosen`[显示,隐藏] `toPos`[显示,隐藏]
- Graph `n47`  · xy=9,570 wh=1265x146 · rel→,n52
- Button `btnQuit`  · data=title=1747----<autogen-end>---- · title=退出 · xy=2,4 wh=238x68 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnQuit
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnQuit
  - TextField `title`  · text=退出 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnQuit
- Graph `n48`  · xy=10,72 wh=221x169 · grp=n17
- TextField `n20`  · text=offz: · xy=12,154 wh=11x34 · grp=n17
- TextInput `scaleZ`  · text=123 · xy=27,155 wh=151x34 · grp=n17 · rel→n20
- TextInput `scaleX`  · text=123 · xy=27,107 wh=151x34 · grp=n17 · rel→n22
- TextField `n22`  · text=offx: · xy=12,106 wh=11x34 · grp=n17
- TextField `n38`  · text=idx: · xy=12,202 wh=16x34 · grp=n17
- Button `btnReplace`  · data=title=3404----<autogen-end>---- · title=替换 · xy=123,54 wh=130x68 · grp=n17 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=130x68 · gear=Disp:Button[disable] · rel→btnReplace
  - Image `btn_yellow_00`  · xy=0,0 wh=130x68 · gear=Disp:Button[up,down] · rel→btnReplace
  - TextField `title`  · text=替换 · xy=65,34 wh=100x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=117,12 wh=0x0 · rel→btnReplace
- TextInput `inputIdx`  · text=123 · xy=27,202 wh=151x34 · grp=n17 · rel→n20
- TextField `n49`  · data=text=12765----<autogen-end>---- · xy=13,73 wh=100x34 · grp=n17
- Group `n17`  · xy=10,54 wh=243x187
- Graph `n50`  · xy=10,255 wh=221x169 · grp=n46
- TextField `n400`  · data=text=12766----<autogen-end>---- · xy=12,259 wh=100x34 · grp=n46
- TextInput `toOffX`  · text=123 · xy=47,294 wh=120x34 · grp=n46 · rel→n44
- TextInput `toOffZ`  · text=123 · xy=46,343 wh=120x34 · grp=n46 · rel→n41
- TextField `n41`  · text=to_offz: · xy=12,343 wh=30x34 · grp=n46
- TextField `n44`  · text=to_offx: · xy=12,295 wh=30x34 · grp=n46
- Button `btnToReplace`  · data=title=3404----<autogen-end>---- · title=替换 · xy=123,240 wh=130x68 · grp=n46 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=130x68 · gear=Disp:Button[disable] · rel→btnToReplace
  - Image `btn_yellow_00`  · xy=0,0 wh=130x68 · gear=Disp:Button[up,down] · rel→btnToReplace
  - TextField `title`  · text=替换 · xy=65,34 wh=100x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=117,12 wh=0x0 · rel→btnToReplace
- Group `n46`  · xy=10,240 wh=243x184 · gear=Disp:toPos[显示]
- Button `btnChoose`  · data=title=1645----gearText=0,1-text_1645|text_12767----<autogen-… · title=取消选中 · xy=1038,4 wh=238x68 · gear=Text:chosen · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnChoose
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnChoose
  - TextField `title`  · text=取消选中 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnChoose
- Button `clear`  · title=清除 · xy=1036,339 wh=238x68 · grp=n52  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→clear
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→clear
  - TextField `title`  · text=清除 · xy=0,0 wh=238x68 · rel→clear
- Button `add`  · data=title=2145----<autogen-end>---- · title=添加 · xy=1037,418 wh=238x68 · grp=n52  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→add
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→add
  - TextField `title`  · text=添加 · xy=0,0 wh=238x68 · rel→add
- Button `back`  · title=复原 · xy=1037,498 wh=238x68 · grp=n52  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→back
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→back
  - TextField `title`  · text=复原 · xy=0,0 wh=238x68 · rel→back
- Group `n52`  · xy=1036,339 wh=239x227 · gear=Disp:chosen[显示] · rel→
- TextInput `patrolInput`  · data=text=3792----<autogen-end>---- · xy=11,573 wh=1263x143 · grp=n53
- Group `n53`  · xy=11,573 wh=1263x143 · rel→n47

---

## Button1  `iqwm1`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · text=进入编辑 · xy=0,0 wh=238x68 · rel→

---

## Button2  `mvk42`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · xy=0,0 wh=238x68 · rel→

---

## Button3  `mt1s7`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→
- Image `n4`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · text=进入编辑 · xy=1,0 wh=238x68 · rel→

---

## Main  `iqwm0`

ctrl: `node`[none,路点,粮草,木材,目的点,阻挡,高度] `chosen`[无,有] `hideNode`[显示,隐藏]
- Button `nodeRoad`  · title=路点 · xy=1039,575 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→nodeRoad
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→nodeRoad
  - TextField `title`  · text=路点 · xy=0,0 wh=238x68 · rel→nodeRoad
- Button `nodeFood`  · data=title=1835----<autogen-end>---- · title=粮草 · xy=1039,497 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→nodeFood
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→nodeFood
  - TextField `title`  · text=粮草 · xy=0,0 wh=238x68 · rel→nodeFood
- Button `nodeWood`  · data=title=6681----<autogen-end>---- · title=木材 · xy=1039,417 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→nodeWood
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→nodeWood
  - TextField `title`  · text=木材 · xy=0,0 wh=238x68 · rel→nodeWood
- Button `btnSave`  · title=保存  · xy=2,4 wh=238x68 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnSave
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnSave
  - TextField `title`  · text=保存  · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnSave
- Button `nodeNone`  · title=空节点 · xy=1039,651 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→nodeNone
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→nodeNone
  - TextField `title`  · text=空节点 · xy=0,0 wh=238x68 · rel→nodeNone
- Button `nodeTarget`  · title=目的点 · xy=1039,336 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→nodeTarget
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→nodeTarget
  - TextField `title`  · text=目的点 · xy=0,0 wh=238x68 · rel→nodeTarget
- TextInput `targetInput`  · text=123 · xy=897,348 wh=133x44 · gear=Disp:node[目的点] · rel→nodeTarget
- Button `btnDelete`  · title=删除节点 · xy=-1,657 wh=238x68 · grp=n17  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→btnDelete
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→btnDelete
  - TextField `title`  · text=删除节点 · xy=0,0 wh=238x68 · rel→btnDelete
- TextField `n11`  · text=x: · xy=6,528 wh=11x34 · grp=n17
- TextInput `inputX`  · text=123 · xy=27,529 wh=151x34 · grp=n17 · rel→n11
- TextField `n13`  · text=z: · xy=5,618 wh=11x34 · grp=n17
- TextInput `inputZ`  · text=123 · xy=23,619 wh=151x34 · grp=n17 · rel→n13
- TextField `n15`  · text=y: · xy=6,576 wh=11x34 · grp=n17
- TextInput `inputY`  · text=123 · xy=25,577 wh=151x34 · grp=n17 · rel→n15
- TextField `n20`  · text=sz: · xy=6,480 wh=21x34 · grp=n17
- TextInput `scaleZ`  · text=123 · xy=31,481 wh=151x34 · grp=n17 · rel→n20
- TextInput `scaleX`  · text=123 · xy=33,433 wh=151x34 · grp=n17 · rel→n22
- TextField `n22`  · text=sx: · xy=5,432 wh=21x34 · grp=n17
- TextInput `rotation`  · text=123 · xy=32,387 wh=151x34 · grp=n17 · rel→n25
- TextField `n25`  · text=rot: · xy=4,386 wh=20x34 · grp=n17
- Group `n17`  · xy=-1,386 wh=238x339 · gear=Disp:chosen[有] · rel→
- Button `nodeBlock`  · title=阻挡 · xy=1039,256 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→nodeBlock
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→nodeBlock
  - TextField `title`  · text=阻挡 · xy=0,0 wh=238x68 · rel→nodeBlock
- Button `nodeDelBlock`  · title=批量删阻挡 · xy=1039,177 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→nodeDelBlock
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→nodeDelBlock
  - TextField `title`  · text=批量删阻挡 · xy=0,0 wh=238x68 · rel→nodeDelBlock
- Button `nodeHide`  · data=gearText=0,1-none|text_3712----<autogen-end>---- · title=隐藏  · xy=1038,9 wh=238x68 · gear=Text:hideNode · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→nodeHide
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→nodeHide
  - TextField `title`  · text=隐藏  · xy=0,0 wh=238x68 · rel→nodeHide
- TextInput `txtId`  · data=prompt=12764----<autogen-end>---- · xy=863,608 wh=152x34 · gear=Disp:node[none] · rel→btnFind
- Button `btnFind`  · title=寻找节点 · xy=806,650 wh=238x68 · gear=Disp:node[none] · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnFind
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnFind
  - TextField `title`  · text=寻找节点 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnFind
- TextInput `blockSize`  · data=text=3792----<autogen-end>---- · xy=897,271 wh=133x44 · gear=Disp:node[阻挡] · rel→nodeBlock
- Button `btnAllDelele`  · title=全删除 · xy=800,497 wh=238x68 · gear=Disp:node[粮草,木材],XY:node · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→btnAllDelele
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→btnAllDelele
  - TextField `title`  · text=全删除 · xy=0,0 wh=238x68 · rel→btnAllDelele

---

## PatrolPos  `is3d5`

- TextField `n0`  · data=text=3792----<autogen-end>---- · xy=-21,-28 wh=40x61

---

## simpleSceneEdit  `90i46`

ctrl: `choosePlace`[关,开]
- Button `btnEnterEdit`  · title=进入编辑 · xy=1041,653 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→btnEnterEdit
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→btnEnterEdit
  - TextField `title`  · text=进入编辑 · xy=0,0 wh=238x68 · rel→btnEnterEdit
- Button `btnChoosePlace`  · title=选取位置 · xy=1043,561 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→btnChoosePlace
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→btnChoosePlace
  - TextField `title`  · text=选取位置 · xy=0,0 wh=238x68 · rel→btnChoosePlace
- TextInput `inputFile`  · text=1 · xy=1059,499 wh=218x34 · gear=Disp:choosePlace[开] · rel→btnChoosePlace
- Button `n5`  · title=保存 · xy=3,6 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→n5
  - Image `n4`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→n5
  - TextField `title`  · text=保存 · xy=1,0 wh=238x68 · rel→n5
- Button `btnCancel`  · title=抹除划线 · xy=792,652 wh=238x68 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=238x68 · gear=Disp:button[up,over] · rel→btnCancel
  - Image `n1`  · xy=0,0 wh=238x68 · gear=Disp:button[down,selectedOver] · rel→btnCancel
  - TextField `title`  · text=抹除划线 · xy=0,0 wh=238x68 · rel→btnCancel

---

