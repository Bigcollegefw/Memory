# ResFirstOcc  `rnu0y7xx`

## Assets

- **Atlas**: ``
- **Image**: `bg_sczl_00`, `bg_sczl_01`, `bg_sczl_02`

---

## ComFirstOccupySub  `sv6d1w9zo8o`

ctrl: `Type`[农田,林地,石场,工坊,白波贼,青州贼] `Bonus`[显示,隐藏] `behavior`[无换地行为,有换地行为] `BanditChallenge`[可挑战（不可直接跳关）,可挑战（可直接跳关）,不可继续挑战（被服务器卡关）,已全部通关] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- extGLoader `n16`  · data=gearIcon=3,4-ui/sceneui/img_bbz.png|ui/sceneui/img_qzz.png-u… · icon=bav2t8sjulmvubiopk · xy=381,159 wh=285x60 · grp=n24 · gear=XY:Type,Icon:Type
- Image `n26`  · xy=238,209 wh=94x34 · grp=n24 · rel→txtName
- TextField `txtName`  · text=1级农田 · xy=249,224 wh=71x39 · grp=n24
- Image `n25`  · xy=238,255 wh=429x74 · grp=n23
- TextField `txtProct`  · data=text=1900----gearText=0,7,8-text_8083|text_8084|text_8219-te… · text=粮草产量 · xy=246,260 wh=48x32 · grp=groupProd1 · gear=Text:Type
- TextField `txtProctCur`  · text=20000/小时 · xy=245,308 wh=103x29 · grp=groupProd1
- TextField `txtProctAdd`  · text=(+2000) · xy=349,308 wh=71x29 · grp=groupProd1 · gear=Disp2:Bonus · rel→txtProctCur
- Group `groupProd1`  · xy=245,260 wh=175x62 · grp=n23
- Group `n23`  · xy=238,255 wh=429x74 · grp=n24 · gear=Disp:Type[农田,林地,石场,工坊]
- List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=278,390 wh=532x116 · grp=groupReward · gear=XY:area,Size:area
- Image `n27`  · xy=237,338 wh=30x98 · grp=n30 · gear=Disp:Type[],XY:area,Size:area,Look:area
- TextField `txtReward`  · data=text=7834----gearText=3-text_4014-text_7834----<autogen-end>… · text=首开奖励 · xy=232,385 wh=41x126 · grp=n30 · gear=Disp:Type[],XY:area,Size:area,Text:Type
- Group `n30`  · xy=232,322 wh=41x126 · grp=groupReward · gear=Disp:Type[农田,林地,石场,工坊,青州贼]
- Group `groupReward`  · xy=232,322 wh=578x126 · grp=n24 · gear=XY:Type
- Group `n24`  · xy=232,129 wh=578x319
- Button `btnClose`  · xy=719,79 wh=50x50  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→btnClose
- Button `btnChallenge`  · data=title=10028----<autogen-end>---- · title=继续挑战 · xy=230,381 wh=190x48 · gear=Disp:Type[白波贼],Disp2:BanditChallenge  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
  - Image `btn_yellow_00`  · xy=0,0 wh=190x48 · gear=Disp:style[黄],Disp2:Button · rel→btnChallenge
  - Image `n7`  · xy=0,0 wh=190x48 · gear=Disp:style[黄],Disp2:Button · rel→btnChallenge
  - Image `n8`  · xy=0,0 wh=190x48 · gear=Disp:style[灰],Disp2:Button · rel→btnChallenge
  - Graph `effGet`  · xy=72,24 wh=1x1
  - TextField `title`  · text=继续挑战 · xy=31,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnChallenge
  - Component `comRedPoint`  · xy=142,3 wh=0x0
- Button `btnNoChallenge`  · title=暂缓挑战 · xy=425,381 wh=190x48 · gear=Disp:Type[白波贼],Disp2:BanditChallenge  · ctrl: `Button`[up,down,disable]
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:Button[disable]
  - Image `btn_blue_00`  · xy=0,0 wh=190x48 · gear=Disp:Button[up,down] · rel→btnNoChallenge
  - TextField `title`  · text=暂缓挑战 · xy=8,7 wh=175x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnNoChallenge
  - Component `comRedPoint`  · xy=186,3 wh=0x0 · rel→btnNoChallenge
- Graph `bgSkip`  · xy=215,433 wh=224x31 · grp=groupSkip
- TextField `txtSkip`  · data=text=9798----<autogen-end>---- · xy=225,434 wh=204x29 · grp=groupSkip
- Group `groupSkip`  · xy=215,433 wh=224x31 · gear=Disp:BanditChallenge[可挑战（可直接跳关）]
- Graph `bgTipsChallenge`  · xy=238,366 wh=376x31 · grp=groupChallenge
- TextField `txtTipsChallenge`  · data=text=12239----gearText=3-text_9498-text_12239----<autogen-en… · text=已全部通关 · xy=427,368 wh=104x29 · grp=groupChallenge · gear=Text:BanditChallenge
- Group `groupChallenge`  · xy=238,366 wh=376x31 · gear=Disp:BanditChallenge[不可继续挑战（被服务器卡关）,已全部通关]
- TextField `txtTips`  · data=text=6957----<autogen-end>---- · xy=166,480 wh=224x32 · gear=Disp:Type[农田,林地,石场,工坊,青州贼]
- Graph `effBg1`  · xy=381,159 wh=1x1 · rel→n16
- Button `btnShare`  · icon=hz0pqm7neet0ipkfso · xy=636,364 wh=50x50 · gear=XY:Type  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btnShare
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]

---

## ResFirstOcc  `nrj61w9zo4p`

ctrl: `Type`[农田（粮草）,林地（木材）,石场（石料）,工坊（铜币）,白波贼,青州贼] `bg`[隐藏,显示]
trans: `in`
- Image `imgBg`  · xy=-160,-120 wh=1600x960 · gear=Disp:bg[显示] · rel→
- Graph `mask`  · xy=0,0 wh=1280x720 · gear=Disp:Type[白波贼] · rel→
- Graph `effBg`  · xy=641,349 wh=1x1 · grp=n31
- Graph `ClickArea`  · xy=385,122 wh=831x435 · grp=n31
- Component `n28`  · xy=470,86 wh=800x600 · grp=n31  · ctrl: `Type`[农田,林地,石场,工坊,白波贼,青州贼] `Bonus`[显示,隐藏] `behavior`[无换地行为,有换地行为] `BanditChallenge`[可挑战（不可直接跳关）,可挑战（可直接跳关）,不可继续挑战（被服务器卡关）,已全部通关] `area`[cn,zh,vi,th,en,kr,jp]
  - extGLoader `n16`  · data=gearIcon=3,4-ui/sceneui/img_bbz.png|ui/sceneui/img_qzz.png-u… · icon=bav2t8sjulmvubiopk · xy=381,159 wh=285x60 · grp=n24 · gear=XY:Type,Icon:Type
  - Image `n26`  · xy=238,209 wh=94x34 · grp=n24 · rel→txtName
  - TextField `txtName`  · text=1级农田 · xy=249,224 wh=71x39 · grp=n24
  - Image `n25`  · xy=238,255 wh=429x74 · grp=n23
  - TextField `txtProct`  · data=text=1900----gearText=0,7,8-text_8083|text_8084|text_8219-te… · text=粮草产量 · xy=246,260 wh=48x32 · grp=groupProd1 · gear=Text:Type
  - TextField `txtProctCur`  · text=20000/小时 · xy=245,308 wh=103x29 · grp=groupProd1
  - TextField `txtProctAdd`  · text=(+2000) · xy=349,308 wh=71x29 · grp=groupProd1 · gear=Disp2:Bonus · rel→txtProctCur
  - Group `groupProd1`  · xy=245,260 wh=175x62 · grp=n23
  - Group `n23`  · xy=238,255 wh=429x74 · grp=n24 · gear=Disp:Type[农田,林地,石场,工坊]
  - List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=278,390 wh=532x116 · grp=groupReward · gear=XY:area,Size:area
  - Image `n27`  · xy=237,338 wh=30x98 · grp=n30 · gear=Disp:Type[],XY:area,Size:area,Look:area
  - TextField `txtReward`  · data=text=7834----gearText=3-text_4014-text_7834----<autogen-end>… · text=首开奖励 · xy=232,385 wh=41x126 · grp=n30 · gear=Disp:Type[],XY:area,Size:area,Text:Type
  - Group `n30`  · xy=232,322 wh=41x126 · grp=groupReward · gear=Disp:Type[农田,林地,石场,工坊,青州贼]
  - Group `groupReward`  · xy=232,322 wh=578x126 · grp=n24 · gear=XY:Type
  - Group `n24`  · xy=232,129 wh=578x319
  - Button `btnClose`  · xy=719,79 wh=50x50  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=0,0 wh=50x50 · rel→btnClose
  - Button `btnChallenge`  · data=title=10028----<autogen-end>---- · title=继续挑战 · xy=230,381 wh=190x48 · gear=Disp:Type[白波贼],Disp2:BanditChallenge  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
    - Image `btn_yellow_00`  · xy=0,0 wh=190x48 · gear=Disp:style[黄],Disp2:Button · rel→btnChallenge
    - Image `n7`  · xy=0,0 wh=190x48 · gear=Disp:style[黄],Disp2:Button · rel→btnChallenge
    - Image `n8`  · xy=0,0 wh=190x48 · gear=Disp:style[灰],Disp2:Button · rel→btnChallenge
    - Graph `effGet`  · xy=72,24 wh=1x1
    - TextField `title`  · text=继续挑战 · xy=31,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnChallenge
    - Component `comRedPoint`  · xy=142,3 wh=0x0
  - Button `btnNoChallenge`  · title=暂缓挑战 · xy=425,381 wh=190x48 · gear=Disp:Type[白波贼],Disp2:BanditChallenge  · ctrl: `Button`[up,down,disable]
    - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:Button[disable]
    - Image `btn_blue_00`  · xy=0,0 wh=190x48 · gear=Disp:Button[up,down] · rel→btnNoChallenge
    - TextField `title`  · text=暂缓挑战 · xy=8,7 wh=175x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnNoChallenge
    - Component `comRedPoint`  · xy=186,3 wh=0x0 · rel→btnNoChallenge
  - Graph `bgSkip`  · xy=215,433 wh=224x31 · grp=groupSkip
  - TextField `txtSkip`  · data=text=9798----<autogen-end>---- · xy=225,434 wh=204x29 · grp=groupSkip
  - Group `groupSkip`  · xy=215,433 wh=224x31 · gear=Disp:BanditChallenge[可挑战（可直接跳关）]
  - Graph `bgTipsChallenge`  · xy=238,366 wh=376x31 · grp=groupChallenge
  - TextField `txtTipsChallenge`  · data=text=12239----gearText=3-text_9498-text_12239----<autogen-en… · text=已全部通关 · xy=427,368 wh=104x29 · grp=groupChallenge · gear=Text:BanditChallenge
  - Group `groupChallenge`  · xy=238,366 wh=376x31 · gear=Disp:BanditChallenge[不可继续挑战（被服务器卡关）,已全部通关]
  - TextField `txtTips`  · data=text=6957----<autogen-end>---- · xy=166,480 wh=224x32 · gear=Disp:Type[农田,林地,石场,工坊,青州贼]
  - Graph `effBg1`  · xy=381,159 wh=1x1 · rel→n16
  - Button `btnShare`  · icon=hz0pqm7neet0ipkfso · xy=636,364 wh=50x50 · gear=XY:Type  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
    - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btnShare
    - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
    - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
    - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
    - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
    - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Group `n31`  · xy=385,86 wh=885x600 · rel→

---

## vi/ComFirstOccupySub  `84hu1w9zoad`

ctrl: `Type`[农田,林地,石场,工坊,白波贼,青州贼] `Bonus`[显示,隐藏] `behavior`[无换地行为,有换地行为] `BanditChallenge`[可挑战（不可直接跳关）,可挑战（可直接跳关）,不可继续挑战（被服务器卡关）,已全部通关] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- extGLoader `n16`  · data=gearIcon=3,4-ui/sceneui/img_bbz.png|ui/sceneui/img_qzz.png-u… · icon=bav2t8sjulmvubiopk · xy=381,159 wh=285x60 · grp=n24 · gear=XY:Type,Icon:Type
- Image `n26`  · xy=238,205 wh=85x42 · grp=n24 · rel→txtName
- TextField `txtName`  · text=1级农田 · xy=249,227 wh=62x34 · grp=n24
- Image `n25`  · xy=238,255 wh=429x74 · grp=n23
- TextField `txtProct`  · data=text=1900----gearText=0,7,8-text_8083|text_8084|text_8219-te… · text=粮草产量 · xy=246,260 wh=48x32 · grp=groupProd1 · gear=Text:Type
- TextField `txtProctCur`  · text=20000/小时 · xy=245,308 wh=103x29 · grp=groupProd1
- TextField `txtProctAdd`  · text=(+2000) · xy=349,308 wh=71x29 · grp=groupProd1 · gear=Disp2:Bonus · rel→txtProctCur
- Group `groupProd1`  · xy=245,260 wh=175x62 · grp=n23
- Group `n23`  · xy=238,255 wh=429x74 · grp=n24 · gear=Disp:Type[农田,林地,石场,工坊]
- List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=394,390 wh=333x116 · grp=groupReward
- Image `n27`  · xy=219,403 wh=39x167 · grp=n30 · gear=Disp:Type[],Look:area
- TextField `txtReward`  · data=text=7834----gearText=3-text_4014-text_7834----<autogen-end>… · xy=219,384 wh=84x29 · grp=n30 · gear=Disp:Type[]
- Group `n30`  · xy=219,369 wh=84x200 · grp=groupReward · gear=Disp:Type[农田,林地,石场,工坊,青州贼]
- Group `groupReward`  · xy=219,332 wh=508x238 · grp=n24 · gear=XY:Type
- Group `n24`  · xy=219,129 wh=508x441
- Button `btnClose`  · xy=719,79 wh=50x50  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→btnClose
- Button `btnChallenge`  · data=title=10028----<autogen-end>---- · title=继续挑战 · xy=230,381 wh=190x48 · gear=Disp:Type[白波贼],Disp2:BanditChallenge  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
  - Image `btn_yellow_00`  · xy=0,0 wh=190x48 · gear=Disp:style[黄],Disp2:Button · rel→btnChallenge
  - Image `n7`  · xy=0,0 wh=190x48 · gear=Disp:style[黄],Disp2:Button · rel→btnChallenge
  - Image `n8`  · xy=0,0 wh=190x48 · gear=Disp:style[灰],Disp2:Button · rel→btnChallenge
  - Graph `effGet`  · xy=72,24 wh=1x1
  - TextField `title`  · text=继续挑战 · xy=31,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnChallenge
  - Component `comRedPoint`  · xy=142,3 wh=0x0
- Button `btnNoChallenge`  · title=暂缓挑战 · xy=425,381 wh=190x48 · gear=Disp:Type[白波贼],Disp2:BanditChallenge  · ctrl: `Button`[up,down,disable]
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:Button[disable]
  - Image `btn_blue_00`  · xy=0,0 wh=190x48 · gear=Disp:Button[up,down] · rel→btnNoChallenge
  - TextField `title`  · text=暂缓挑战 · xy=8,7 wh=175x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnNoChallenge
  - Component `comRedPoint`  · xy=186,3 wh=0x0 · rel→btnNoChallenge
- Graph `bgSkip`  · xy=215,433 wh=224x31 · grp=groupSkip
- TextField `txtSkip`  · data=text=9798----<autogen-end>---- · xy=225,434 wh=204x29 · grp=groupSkip
- Group `groupSkip`  · xy=215,433 wh=224x31 · gear=Disp:BanditChallenge[可挑战（可直接跳关）]
- Graph `bgTipsChallenge`  · xy=238,366 wh=376x31 · grp=groupChallenge
- TextField `txtTipsChallenge`  · data=text=12239----gearText=3-text_9498-text_12239----<autogen-en… · text=已全部通关 · xy=427,368 wh=104x29 · grp=groupChallenge · gear=Text:BanditChallenge
- Group `groupChallenge`  · xy=238,366 wh=376x31 · gear=Disp:BanditChallenge[不可继续挑战（被服务器卡关）,已全部通关]
- TextField `txtTips`  · data=text=6957----<autogen-end>---- · xy=166,480 wh=224x32 · gear=Disp:Type[农田,林地,石场,工坊,青州贼]
- Graph `effBg1`  · xy=381,159 wh=1x1 · rel→n16
- Button `btnShare`  · icon=hz0pqm7neet0ipkfso · xy=636,364 wh=50x50 · gear=XY:Type  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btnShare
  - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]

---

## vi/ResFirstOcc  `84hu1w9zoae`

ctrl: `Type`[农田（粮草）,林地（木材）,石场（石料）,工坊（铜币）,白波贼,青州贼] `bg`[隐藏,显示]
trans: `in`
- Image `imgBg`  · xy=-160,-120 wh=1600x960 · gear=Disp:bg[显示] · rel→
- Graph `mask`  · xy=0,0 wh=1280x720 · gear=Disp:Type[白波贼] · rel→
- Graph `effBg`  · xy=641,349 wh=1x1 · grp=n31
- Graph `ClickArea`  · xy=385,122 wh=831x435 · grp=n31
- Component `n28`  · xy=470,86 wh=800x600 · grp=n31  · ctrl: `Type`[农田,林地,石场,工坊,白波贼,青州贼] `Bonus`[显示,隐藏] `behavior`[无换地行为,有换地行为] `BanditChallenge`[可挑战（不可直接跳关）,可挑战（可直接跳关）,不可继续挑战（被服务器卡关）,已全部通关] `area`[cn,zh,vi,th,en,kr,jp]
  - extGLoader `n16`  · data=gearIcon=3,4-ui/sceneui/img_bbz.png|ui/sceneui/img_qzz.png-u… · icon=bav2t8sjulmvubiopk · xy=381,159 wh=285x60 · grp=n24 · gear=XY:Type,Icon:Type
  - Image `n26`  · xy=238,209 wh=94x34 · grp=n24 · rel→txtName
  - TextField `txtName`  · text=1级农田 · xy=249,224 wh=71x39 · grp=n24
  - Image `n25`  · xy=238,255 wh=429x74 · grp=n23
  - TextField `txtProct`  · data=text=1900----gearText=0,7,8-text_8083|text_8084|text_8219-te… · text=粮草产量 · xy=246,260 wh=48x32 · grp=groupProd1 · gear=Text:Type
  - TextField `txtProctCur`  · text=20000/小时 · xy=245,308 wh=103x29 · grp=groupProd1
  - TextField `txtProctAdd`  · text=(+2000) · xy=349,308 wh=71x29 · grp=groupProd1 · gear=Disp2:Bonus · rel→txtProctCur
  - Group `groupProd1`  · xy=245,260 wh=175x62 · grp=n23
  - Group `n23`  · xy=238,255 wh=429x74 · grp=n24 · gear=Disp:Type[农田,林地,石场,工坊]
  - List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=278,390 wh=532x116 · grp=groupReward · gear=XY:area,Size:area
  - Image `n27`  · xy=237,338 wh=30x98 · grp=n30 · gear=Disp:Type[],XY:area,Size:area,Look:area
  - TextField `txtReward`  · data=text=7834----gearText=3-text_4014-text_7834----<autogen-end>… · text=首开奖励 · xy=232,385 wh=41x126 · grp=n30 · gear=Disp:Type[],XY:area,Size:area,Text:Type
  - Group `n30`  · xy=232,322 wh=41x126 · grp=groupReward · gear=Disp:Type[农田,林地,石场,工坊,青州贼]
  - Group `groupReward`  · xy=232,322 wh=578x126 · grp=n24 · gear=XY:Type
  - Group `n24`  · xy=232,129 wh=578x319
  - Button `btnClose`  · xy=719,79 wh=50x50  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=0,0 wh=50x50 · rel→btnClose
  - Button `btnChallenge`  · data=title=10028----<autogen-end>---- · title=继续挑战 · xy=230,381 wh=190x48 · gear=Disp:Type[白波贼],Disp2:BanditChallenge  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
    - Image `btn_yellow_00`  · xy=0,0 wh=190x48 · gear=Disp:style[黄],Disp2:Button · rel→btnChallenge
    - Image `n7`  · xy=0,0 wh=190x48 · gear=Disp:style[黄],Disp2:Button · rel→btnChallenge
    - Image `n8`  · xy=0,0 wh=190x48 · gear=Disp:style[灰],Disp2:Button · rel→btnChallenge
    - Graph `effGet`  · xy=72,24 wh=1x1
    - TextField `title`  · text=继续挑战 · xy=31,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnChallenge
    - Component `comRedPoint`  · xy=142,3 wh=0x0
  - Button `btnNoChallenge`  · title=暂缓挑战 · xy=425,381 wh=190x48 · gear=Disp:Type[白波贼],Disp2:BanditChallenge  · ctrl: `Button`[up,down,disable]
    - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:Button[disable]
    - Image `btn_blue_00`  · xy=0,0 wh=190x48 · gear=Disp:Button[up,down] · rel→btnNoChallenge
    - TextField `title`  · text=暂缓挑战 · xy=8,7 wh=175x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnNoChallenge
    - Component `comRedPoint`  · xy=186,3 wh=0x0 · rel→btnNoChallenge
  - Graph `bgSkip`  · xy=215,433 wh=224x31 · grp=groupSkip
  - TextField `txtSkip`  · data=text=9798----<autogen-end>---- · xy=225,434 wh=204x29 · grp=groupSkip
  - Group `groupSkip`  · xy=215,433 wh=224x31 · gear=Disp:BanditChallenge[可挑战（可直接跳关）]
  - Graph `bgTipsChallenge`  · xy=238,366 wh=376x31 · grp=groupChallenge
  - TextField `txtTipsChallenge`  · data=text=12239----gearText=3-text_9498-text_12239----<autogen-en… · text=已全部通关 · xy=427,368 wh=104x29 · grp=groupChallenge · gear=Text:BanditChallenge
  - Group `groupChallenge`  · xy=238,366 wh=376x31 · gear=Disp:BanditChallenge[不可继续挑战（被服务器卡关）,已全部通关]
  - TextField `txtTips`  · data=text=6957----<autogen-end>---- · xy=166,480 wh=224x32 · gear=Disp:Type[农田,林地,石场,工坊,青州贼]
  - Graph `effBg1`  · xy=381,159 wh=1x1 · rel→n16
  - Button `btnShare`  · icon=hz0pqm7neet0ipkfso · xy=636,364 wh=50x50 · gear=XY:Type  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
    - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=46x46 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→btnShare
    - Graph `n5`  · xy=12,11 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
    - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=10,6 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
    - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
    - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
    - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Group `n31`  · xy=385,86 wh=885x600 · rel→

---

