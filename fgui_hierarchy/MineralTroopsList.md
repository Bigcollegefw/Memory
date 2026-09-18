# MineralTroopsList  `sfsmjjq9`

## Assets

- **Atlas**: ``
- **Image**: `bg`, `bg_set_troops`, `btn_tanchaung_list_close`, `btn_tongyong_m2_01`, `btn_tongyong_m3_00`, `hero_img_00_kuang`, `icon_suoding`

---

## BtnBack  `j8yyd`

ctrl: `button`[up,down,over,selectedOver]
- Image `imageBtn`  · xy=69,22 wh=142x53
- TextField `n4`  · data=text=5931----<autogen-end>---- · xy=22,8 wh=91x31

---

## BtnClose  `j8yyc`

ctrl: `button`[up,down,over,selectedOver]
- Image `btnClose`  · xy=0,0 wh=20x20

---

## BtnGo  `j8yya`

ctrl: `button`[up,down,over,selectedOver]
- Image `imageBtn`  · xy=0,0 wh=136x46
- TextField `txtGo`  · data=text=12971----<autogen-end>---- · xy=14,3 wh=110x44

---

## ComTroops  `j8yy3`

ctrl: `choose`[否,是] `unlock`[是,否]
- Image `imageBg`  · xy=0,0 wh=122x82
- Image `imageTroops`  · xy=0,3 wh=120x78 · gear=Disp:unlock[是]
- Image `imageKuang`  · xy=61,40 wh=122x82 · gear=Disp:choose[否]
- Image `imageChoose`  · xy=0,0 wh=122x82 · gear=Disp:choose[是]
- Image `imageSuo`  · xy=61,41 wh=42x42 · gear=Disp:unlock[否]
- TextField `n5`  · text=第%s采集部曲 · xy=-7,83 wh=138x23

---

## MineralTroopsList  `kiko0`

ctrl: `status`[采集中,空闲中,未解锁] `chosen`[未选中部曲,选中部曲]
- Image `imageBg`  · xy=261,174 wh=522x348
- TextField `txtTitle`  · data=text=1191----<autogen-end>---- · xy=261,20 wh=121x30
- List `listTroops`  → item: `ui://sfsmjjq9j8yy3`  · xy=51,67 wh=416x103
- Button `btnClose`  · xy=488,2 wh=20x20  · ctrl: `button`[up,down,over,selectedOver]
  - Image `btnClose`  · xy=0,0 wh=20x20
- Button `btnBack`  · xy=261,281 wh=136x46 · grp=work  · ctrl: `button`[up,down,over,selectedOver]
  - Image `imageBtn`  · xy=69,22 wh=142x53
  - TextField `n4`  · data=text=5931----<autogen-end>---- · xy=22,8 wh=91x31
- TextField `txtTxTy`  · text=X:%s Y:%s · xy=171,305 wh=180x31 · grp=work
- TextField `txtWorkDistance`  · text=%s米 · xy=214,232 wh=92x25 · grp=work
- TextField `txtWorkNum`  · text=采集量：%s · xy=164,194 wh=199x31 · grp=work
- Group `work`  · xy=164,194 wh=199x142 · gear=Disp:status[采集中],Disp2:chosen
- Button `btnGo`  · xy=261,281 wh=136x46 · grp=free  · ctrl: `button`[up,down,over,selectedOver]
  - Image `imageBtn`  · xy=0,0 wh=136x46
  - TextField `txtGo`  · data=text=12971----<autogen-end>---- · xy=14,3 wh=110x44
- TextField `txtFreeDistance`  · text=%s米 · xy=214,232 wh=92x25 · grp=free
- Group `free`  · xy=193,232 wh=136x72 · gear=Disp:status[空闲中],Disp2:chosen
- TextField `txtUnlockTips`  · text=%s科技解锁队列 · xy=174,266 wh=146x29 · grp=lock
- Image `imageUnlockIcon`  · xy=329,266 wh=15x30 · grp=lock
- Group `lock`  · xy=174,266 wh=170x31 · gear=Disp:status[未解锁],Disp2:chosen

---

