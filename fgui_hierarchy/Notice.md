# Notice  `eh0lwmik`

## Assets

- **Atlas**: ``
- **Image**: `bg_notice`, `btn_noitce01`, `btn_notice_dianji00`, `icon_noitce_xin`, `icon_noitce_zhiding`, `img_hw`, `img_xian`, `vi/icon_noitce_zhiding`

---

## ButtonMainTitle  `kjq94`

ctrl: `Seclet`[未选中,选中] `Tag`[置顶,活动,Q&A,攻略] `New`[正常,新公告]
- Image `n9`  · xy=0,1 wh=220x60 · gear=Disp:Seclet[未选中]
- Image `btn_yellow_00`  · xy=0,0 wh=220x60 · gear=Disp:Seclet[选中]
- TextField `title`  · xy=30,8 wh=175x47 · gear=Color:Seclet · rel→btn_yellow_00
- Graph `graphEff`  · xy=140,33 wh=0x0
- Image `bgJilvhuode1`  · xy=0,0 wh=38x62 · gear=Disp:Tag[置顶]
- TextField `txtZhiding`  · data=text=1272----<autogen-end>---- · xy=-1,-2 wh=28x56 · gear=Disp:Tag[置顶]
- Image `bgJilvhuode2`  · xy=0,0 wh=38x62 · gear=Disp:Tag[活动]
- TextField `txtHuodong`  · data=text=1014----<autogen-end>---- · xy=-1,-2 wh=28x56 · gear=Disp:Tag[活动]
- Image `bgJilvhuode3`  · xy=0,0 wh=38x62 · gear=Disp:Tag[Q&A]
- TextField `txtQA`  · data=text=5218----<autogen-end>---- · xy=0,-3 wh=28x61 · gear=Disp:Tag[Q&A]
- Image `bgJilvhuode`  · xy=0,0 wh=38x62 · gear=Disp:Tag[攻略]
- TextField `txtGonglue`  · data=text=5219----<autogen-end>---- · xy=0,-3 wh=28x56 · gear=Disp:Tag[攻略]
- Image `n31`  · xy=201,1 wh=16x16 · gear=Disp:New[新公告]
- TextField `n32`  · data=text=9213----<autogen-end>---- · xy=190,6 wh=24x29 · gear=Disp:New[新公告]

---

## ConfirmBg_00  `n14fc`

- Image `bg1`  · xy=-160,-120 wh=1600x960 · rel→

---

## Notice  `ctqm0`

ctrl: `area`[cn,zh,vi,th,en,kr,jp]
- Component `bg1`  · xy=0,0 wh=1280x720 · rel→
  - Image `bg1`  · xy=-160,-120 wh=1600x960 · rel→bg1
- Image `n50`  · xy=-170,100 wh=1620x520
- List `ListMainTittle`  → item: `ui://eh0lwmikkjq94`  · xy=166,153 wh=228x410
- TextField `txtSubtitle`  · data=text=12950----<autogen-end>---- · xy=413,151 wh=749x34 · grp=Subtitle
- Group `Subtitle`  · xy=413,151 wh=749x34
- List `listText`  → item: `ui://8j9fnm87jpuwkfae`  · xy=412,186 wh=751x348
- Image `txtTitle`  · data=src=ui/notice/txt_gg.png----<autogen-end>---- · xy=66,149 wh=71x169
- Button `close`  · xy=1179,103 wh=50x50  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→close
- Image `n54`  · xy=1129,537 wh=38x36
- Button `btn_fb`  · icon=hz0pqm7neet0ipkfso · xy=80,460 wh=50x50 · grp=n57  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btn_fb
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Button `btn_dc`  · icon=hz0pqm7neet0ipkfso · xy=80,512 wh=50x50 · grp=n57  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btn_dc
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Group `n57`  · xy=80,460 wh=50x102 · gear=Disp:area[vi] · rel→ListMainTittle
- Button `btnKrNaver`  · icon=hz0pqm7neet0ipkfso · xy=78,280 wh=50x50 · grp=n60  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7nsjji1w9zos5 · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btnKrNaver
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Button `btnKrDC`  · icon=hz0pqm7neet0ipkfso · xy=76,342 wh=50x50 · grp=n60  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btnKrDC
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Group `n60`  · xy=76,280 wh=52x112 · gear=Disp:area[kr] · rel→ListMainTittle

---

## vi/ButtonMainTitle  `cilmk`

ctrl: `Seclet`[未选中,选中] `Tag`[置顶,活动,Q&A,攻略] `New`[正常,新公告]
- Image `n9`  · xy=0,1 wh=220x60 · gear=Disp:Seclet[未选中]
- Image `btn_yellow_00`  · xy=0,0 wh=220x60 · gear=Disp:Seclet[选中]
- TextField `title`  · xy=31,8 wh=175x47 · gear=Color:Seclet · rel→btn_yellow_00
- Graph `graphEff`  · xy=140,33 wh=0x0
- Image `bgJilvhuode1`  · xy=0,0 wh=48x22 · gear=Disp:Tag[置顶] · rel→txtZhiding
- TextField `txtZhiding`  · data=text=1272----<autogen-end>---- · xy=-1,-3 wh=40x26 · gear=Disp:Tag[置顶]
- Image `bgJilvhuode2`  · xy=0,0 wh=33x22 · gear=Disp:Tag[活动] · rel→txtHuodong
- TextField `txtHuodong`  · data=text=1014----<autogen-end>---- · xy=1,-3 wh=23x26 · gear=Disp:Tag[活动]
- Image `bgJilvhuode3`  · xy=0,0 wh=48x22 · gear=Disp:Tag[Q&A] · rel→txtQA
- TextField `txtQA`  · data=text=5218----<autogen-end>---- · xy=0,-3 wh=40x26 · gear=Disp:Tag[Q&A]
- Image `bgJilvhuode`  · xy=0,0 wh=48x22 · gear=Disp:Tag[攻略] · rel→txtGonglue
- TextField `txtGonglue`  · data=text=5219----<autogen-end>---- · xy=-1,-3 wh=40x26 · gear=Disp:Tag[攻略]
- Image `n31`  · xy=201,1 wh=16x16 · gear=Disp:New[新公告]
- TextField `n32`  · data=text=9213----<autogen-end>---- · xy=190,6 wh=24x29 · gear=Disp:New[新公告]

---

## vi/Notice  `tk8gm`

ctrl: `area`[cn,zh,vi,th,en,kr,jp]
- Component `bg1`  · xy=0,0 wh=1280x720 · rel→
  - Image `bg1`  · xy=-160,-120 wh=1600x960 · rel→bg1
- Image `n50`  · xy=-170,100 wh=1620x520
- List `ListMainTittle`  → item: `ui://eh0lwmikkjq94`  · xy=166,153 wh=228x410
- TextField `txtSubtitle`  · data=text=12950----<autogen-end>---- · xy=413,151 wh=749x34 · grp=Subtitle
- Group `Subtitle`  · xy=413,151 wh=749x34
- List `listText`  → item: `ui://8j9fnm87jpuwkfae`  · xy=412,186 wh=751x348
- Image `txtTitle`  · data=src=ui/notice/txt_gg.png----<autogen-end>---- · xy=157,149 wh=71x169
- Button `close`  · xy=1179,103 wh=50x50  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→close
- Image `n54`  · xy=1129,537 wh=38x36
- Button `btn_fb`  · icon=hz0pqm7neet0ipkfso · xy=80,460 wh=50x50 · grp=n57  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btn_fb
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Button `btn_dc`  · icon=hz0pqm7neet0ipkfso · xy=80,512 wh=50x50 · grp=n57  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btn_dc
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Group `n57`  · xy=80,460 wh=50x102 · gear=Disp:area[vi] · rel→ListMainTittle
- Button `btnKrNaver`  · icon=hz0pqm7neet0ipkfso · xy=78,280 wh=50x50 · grp=n60  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7nsjji1w9zos5 · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btnKrNaver
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Button `btnKrDC`  · icon=hz0pqm7neet0ipkfso · xy=76,342 wh=50x50 · grp=n60  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btnKrDC
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Group `n60`  · xy=76,280 wh=52x112 · gear=Disp:area[kr] · rel→ListMainTittle

---

