# Dialog  `qrpg1gdq`

## Assets

- **Atlas**: ``
- **Image**: `bg_title_name`, `bg_wenzizhiyin`, `btn_chat_01`, `btn_dh`, `btn_dh_01`, `btn_dh_02`, `btn_dh1`, `btn_dh2`, `icon_dialogbox_jan`, `icon_jt`

---

## ButtonCommon_L_blue11  `opynlm89og`

ctrl: `Button`[up,down,disabled] `ifChoose`[派遣,搁置]
- Image `n9`  · xy=0,0 wh=360x66 · gear=Disp:ifChoose[派遣]
- Image `n10`  · xy=0,0 wh=360x66 · gear=Disp:ifChoose[搁置]
- TextField `title`  · xy=151,16 wh=74x36 · gear=Disp:Button[up,down,2,disabled],Color:Button

---

## ButtonMiniGame  `nrj6lm89q4`

ctrl: `Button`[up,down,disabled] `State`[未完成,已完成] `Type`[前往,搁置]
- Image `btn_NotGo`  · xy=0,0 wh=204x56 · gear=Disp:Type[搁置] · rel→
- Image `n8`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[未完成] · rel→
- Image `btn_blue_00`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[已完成] · rel→
- Group `n9`  · xy=0,0 wh=204x56 · gear=Disp:Type[前往]
- TextField `title`  · text=@按钮 · xy=91,27 wh=69x34 · gear=Color:State · rel→

---

## ComDialogueContent  `k391lm89qc`

- RichTextField `txtDialogue`  · xy=0,0 wh=1050x104

---

## DialogBox  `llyb2`

ctrl: `ifChoose`[否,是] `skip`[隐藏,显示] `MiniGame`[隐藏,显示] `ifShowBg`[否,是] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in` `t1`
- extGLoader `imgRoles`  · icon=hz0pqm7nglk782 · xy=-160,-120 wh=1600x960 · rel→
- Graph `effSpine`  · xy=0,720 wh=0x0 · rel→
- Image `imgBg`  · xy=639,360 wh=1600x960 · gear=Disp:ifShowBg[否] · rel→
- Graph `ClickBg`  · xy=-173,-172 wh=1620x1180 · gear=Disp:ifChoose[否] · rel→
- List `listContent`  → item: `ui://qrpg1gdqk391lm89qc`  · xy=70,589 wh=1050x104 · grp=groupframe · gear=Disp:ifShowBg[否] · rel→
- List `n51`  · xy=-208,80 wh=200x300 · grp=groupframe
- Image `n33`  · xy=70,543 wh=160x38 · grp=groupRoleName · rel→txtRoleNameOwn,txtRoleNameOthers
- TextField `txtRoleNameOwn`  · xy=122,543 wh=56x36 · grp=groupRoleName
- TextField `txtRoleNameOthers`  · xy=122,543 wh=56x36 · grp=groupRoleName
- Group `groupRoleName`  · xy=70,543 wh=160x38 · grp=groupframe · gear=Disp:ifShowBg[否],Size:area · rel→
- Group `groupframe`  · xy=-208,80 wh=1328x613 · rel→
- Graph `effNextstep`  · data=uiEffect=10146 · xy=1190,640 wh=0x0 · gear=Disp:ifShowBg[否] · rel→
- extGLoader `bgLoader`  · xy=640,360 wh=1600x452 · gear=Disp:ifShowBg[是] · rel→
- TextField `txtPangBai`  · text=旁白文字 · xy=636,520 wh=842x82 · gear=Disp:ifShowBg[是] · rel→
- List `listChoose`  → item: `ui://qrpg1gdqopynlm89og`  · xy=813,202 wh=376x297 · gear=XY:area,Size:area,Disp2:ifChoose · rel→
- Button `btnSkip`  · data=title=6706----<autogen-end>---- · xy=578,244 wh=100x42 · gear=Disp:skip[显示] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n5`  · data=src=ui/cgdialogue/btn_skip.png----<autogen-end>---- · xy=0,0 wh=98x42
- Button `btnSC`  · data=title=7098----<autogen-end>---- · title=前往磨坊 · xy=951,230 wh=204x56 · grp=groupMiniGame  · ctrl: `Button`[up,down,disabled] `State`[未完成,已完成] `Type`[前往,搁置]
  - Image `btn_NotGo`  · xy=0,0 wh=204x56 · gear=Disp:Type[搁置] · rel→btnSC
  - Image `n8`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[未完成] · rel→btnSC
  - Image `btn_blue_00`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[已完成] · rel→btnSC
  - Group `n9`  · xy=0,0 wh=204x56 · gear=Disp:Type[前往]
  - TextField `title`  · text=前往磨坊 · xy=91,27 wh=100x34 · gear=Color:State · rel→btnSC
- Button `btnMNLM`  · data=title=7099----<autogen-end>---- · title=前往木工坊 · xy=951,304 wh=204x56 · grp=groupMiniGame  · ctrl: `Button`[up,down,disabled] `State`[未完成,已完成] `Type`[前往,搁置]
  - Image `btn_NotGo`  · xy=0,0 wh=204x56 · gear=Disp:Type[搁置] · rel→btnMNLM
  - Image `n8`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[未完成] · rel→btnMNLM
  - Image `btn_blue_00`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[已完成] · rel→btnMNLM
  - Group `n9`  · xy=0,0 wh=204x56 · gear=Disp:Type[前往]
  - TextField `title`  · text=前往木工坊 · xy=91,27 wh=124x34 · gear=Color:State · rel→btnMNLM
- Button `btnKC`  · title=前往炼铁坊 · xy=951,378 wh=204x56 · grp=groupMiniGame  · ctrl: `Button`[up,down,disabled] `State`[未完成,已完成] `Type`[前往,搁置]
  - Image `btn_NotGo`  · xy=0,0 wh=204x56 · gear=Disp:Type[搁置] · rel→btnKC
  - Image `n8`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[未完成] · rel→btnKC
  - Image `btn_blue_00`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[已完成] · rel→btnKC
  - Group `n9`  · xy=0,0 wh=204x56 · gear=Disp:Type[前往]
  - TextField `title`  · text=前往炼铁坊 · xy=91,27 wh=76x34 · gear=Color:State · rel→btnKC
- Button `btnQuit`  · data=title=7126----<autogen-end>---- · title=暂且搁置 · xy=951,452 wh=204x56 · grp=groupMiniGame  · ctrl: `Button`[up,down,disabled] `State`[未完成,已完成] `Type`[前往,搁置]
  - Image `btn_NotGo`  · xy=0,0 wh=204x56 · gear=Disp:Type[搁置] · rel→btnQuit
  - Image `n8`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[未完成] · rel→btnQuit
  - Image `btn_blue_00`  · xy=0,0 wh=204x56 · grp=n9 · gear=Disp:State[已完成] · rel→btnQuit
  - Group `n9`  · xy=0,0 wh=204x56 · gear=Disp:Type[前往]
  - TextField `title`  · text=暂且搁置 · xy=91,27 wh=52x34 · gear=Color:State · rel→btnQuit
- Group `groupMiniGame`  · xy=951,230 wh=204x278 · gear=Disp:MiniGame[显示],XY:area,Size:area · rel→
- Image `n50`  · xy=1203,526 wh=22x28 · gear=Disp:ifShowBg[是] · rel→

---

