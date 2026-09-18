# SceneTTool  `q47ce0bh`

## Assets

- **Atlas**: ``
- **Image**: `bg_com_tanchuang_00`, `bg_com_tips_00`, `bne_delete`, `btn_close_com_01`, `btn_fanye_02`, `btn_huhuan`, `btn_qw`, `btn_tab_1`, `icon_reddot`

---

## ButtonClose  `7teq7b`

ctrl: `button`[up,down,over,selectedOver]
- Image `n4`  · xy=0,0 wh=70x70 · gear=Color:button · rel→

---

## ButtonControlPoint  `lq3z7t`

ctrl: `button`[up,down] `style`[,]
- Image `n9`  · xy=10,10 wh=20x20 · gear=Color:button
- TextField `title`  · text=(1111.11,1111.11) · xy=10,-3 wh=159x34 · gear=Disp:style[]
- TextInput `input`  · text=(111,111) · xy=10,-3 wh=88x34 · gear=Disp:style[]

---

## ButtonDelete  `ax707k`

ctrl: `button`[up,down]
- Image `n3`  · xy=0,0 wh=40x40 · gear=Color:button

---

## ButtonFold  `7teq7f`

ctrl: `button`[up,down,over] `pos`[左侧,右侧]
- Image `n4`  · xy=0,0 wh=30x80 · rel→
- Image `n6`  · xy=15,40 wh=20x40 · grp=groupLeft · gear=Disp:button[down,over] · rel→
- Image `n8`  · xy=15,40 wh=20x40 · grp=groupLeft · gear=Disp:button[up] · rel→
- Group `groupLeft`  · xy=5,20 wh=20x40 · gear=Disp:pos[左侧] · rel→
- Image `n11`  · xy=15,40 wh=20x40 · grp=groupRight · gear=Disp:button[up] · rel→
- Image `n12`  · xy=15,40 wh=20x40 · grp=groupRight · gear=Disp:button[down,over] · rel→
- Group `groupRight`  · xy=5,20 wh=20x40 · gear=Disp:pos[右侧] · rel→

---

## ButtonFoldNoDownAndOver  `t5gh85`

ctrl: `button`[up,down,over] `dir`[左,右]
- Image `n4`  · xy=0,0 wh=30x80 · rel→
- Image `n8`  · xy=15,40 wh=20x40 · gear=Disp:dir[右] · rel→
- Image `n11`  · xy=15,40 wh=20x40 · gear=Disp:dir[左] · rel→

---

## ButtonNormal  `7teq7e`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=0,0 wh=120x42 · rel→
- RichTextField `title`  · text=@标题 · xy=0,0 wh=120x42 · gear=Color:button · rel→

---

## ButtonPivotPoint  `lq3z7s`

ctrl: `button`[up,down]
- Image `n3`  · xy=11,11 wh=22x22 · gear=Color:button
- TextField `title`  · text=(1111.11,1111.11) · xy=11,-3 wh=198x42

---

## ButtonPoint  `lq3z7o`

ctrl: `button`[up,down]
- Image `n3`  · xy=11,11 wh=22x22 · gear=Color:button
- TextField `title`  · text=(1111.11,1111.11) · xy=11,-3 wh=198x42

---

## ButtonPointBase  `t5gh81`

ctrl: `button`[up,down] `style`[,,,] `dir`[上,下,左,右]
- Image `n3`  · xy=11,11 wh=22x22 · gear=Disp:style[],Color:button · rel→
- Image `n6`  · xy=11,11 wh=20x20 · gear=Disp:style[],Color:button · rel→
- Image `n8`  · xy=11,11 wh=20x20 · gear=Disp:style[]
- Image `n7`  · xy=0,0 wh=22x22 · gear=Disp:style[] · rel→
- TextField `title`  · text=(1111.11,1111.11) · xy=11,-3 wh=198x42 · gear=Disp:button[down,2],XY:dir,Color:style · rel→

---

## ButtonToggle  `7teq7d`

ctrl: `button`[up,down] `style`[,]
- Image `n6`  · xy=0,0 wh=175x75 · gear=Disp:style[] · rel→
- Image `n3`  · xy=0,0 wh=75x75 · grp=n5 · gear=Color:button
- RichTextField `title`  · text=@标题 · xy=75,0 wh=100x75 · grp=n5 · gear=Color:button
- Group `n5`  · xy=0,0 wh=175x75 · rel→

---

## CmdDebugger  `d1ov8h`

ctrl: `cmdlist`[隐藏,显示] `menu`[隐藏,显示]
- Graph `bg`  · xy=0,0 wh=800x720 · rel→
- List `listContent`  → item: `ui://q47ce0bhd1ov8i`  · xy=0,686 wh=800x686 · rel→bg,
- Graph `bgListCmd`  · xy=0,686 wh=686x368 · grp=groupCmdLIst · rel→listCmd
- List `listCmd`  → item: `ui://q47ce0bhd1ov8i`  · xy=0,686 wh=686x368 · grp=groupCmdLIst · rel→inputCmd,bg
- Group `groupCmdLIst`  · xy=0,318 wh=686x368 · gear=Disp:cmdlist[显示]
- Graph `bgInputCmd`  · xy=0,720 wh=800x34 · rel→inputCmd
- TextInput `inputCmd`  · xy=0,720 wh=800x34 · rel→bg
- Component `comMenu`  · xy=516,292 wh=160x90 · gear=Disp:menu[显示]
  - Image `n2`  · xy=0,0 wh=160x90 · rel→comMenu
  - Button `btnCopy`  · title=复制 · xy=20,24 wh=120x42 · rel→comMenu  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n3`  · xy=0,0 wh=120x42 · rel→btnCopy
    - RichTextField `title`  · text=复制 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnCopy

---

## ComboCoordCopyFormat  `p30u8d`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=120x42 · gear=Disp:button[up] · rel→
- Image `n1`  · xy=0,0 wh=120x42 · gear=Disp:button[over] · rel→
- Image `n2`  · xy=0,0 wh=120x42 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · text=文本 · xy=0,0 wh=120x42 · rel→

---

## ComboCoordCopyFormat_item  `p30u8b`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=120x42 · gear=Disp:button[over] · rel→
- Image `n1`  · xy=0,0 wh=120x42 · gear=Disp:button[down,selectedOver] · rel→
- Image `n2`  · xy=0,0 wh=120x42 · gear=Disp:button[up] · rel→
- TextField `title`  · xy=0,0 wh=120x42 · rel→

---

## ComboCoordCopyFormat_popup  `p30u8c`

- Image `n0`  · xy=0,0 wh=120x200 · rel→
- List `list`  → item: `ui://q47ce0bhp30u8b`  · xy=0,0 wh=120x200 · rel→

---

## ComCameraWindow  `7teq7c`

- Component `comTitle`  · xy=0,0 wh=400x250 · rel→  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
  - Graph `n6`  · xy=0,0 wh=400x250 · rel→comTitle
  - Image `n7`  · xy=0,0 wh=400x250 · grp=n9 · rel→comTitle
  - Graph `n8`  · xy=200,55 wh=330x2 · grp=n9 · rel→comTitle
  - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
  - Image `n0`  · xy=0,0 wh=400x250 · gear=Disp:bg[] · rel→comTitle
  - Button `btnClose`  · xy=323,6 wh=50x50 · gear=Disp:close[显示] · rel→comTitle  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
  - TextField `title`  · xy=200,30 wh=85x42 · gear=Disp:title[显示] · rel→comTitle
- TextField `txtPosDes`  · data=text=2430----<autogen-end>---- · xy=30,74 wh=64x42 · grp=groupPosition
- Group `groupPosition`  · xy=30,74 wh=342x42 · grp=groupInfos
- Group `groupInfos`  · xy=30,74 wh=349x170
- TextField `txtXDes`  · text=X: · xy=99,74 wh=13x42 · grp=groupPosition
- TextInput `inputX`  · text=1234 · xy=133,74 wh=100x42 · grp=groupPosition
- TextField `txtZDes`  · text=Z: · xy=238,74 wh=13x42 · grp=groupPosition
- TextInput `inputZ`  · text=1234 · xy=272,74 wh=100x42 · grp=groupPosition
- Group `groupView`  · xy=33,119 wh=207x42 · grp=groupInfos
- Button `btnDrag`  · title=拖拽 · xy=204,169 wh=175x75 · grp=groupBtn  · ctrl: `button`[up,down] `style`[,]
  - Image `n6`  · xy=0,0 wh=175x75 · gear=Disp:style[] · rel→btnDrag
  - Image `n3`  · xy=0,0 wh=75x75 · grp=n5 · gear=Color:button
  - RichTextField `title`  · text=拖拽 · xy=75,0 wh=100x75 · grp=n5 · gear=Color:button
  - Group `n5`  · xy=0,0 wh=175x75 · rel→btnDrag
- Button `btnScale`  · title=缩放 · xy=34,164 wh=175x75 · grp=groupBtn  · ctrl: `button`[up,down] `style`[,]
  - Image `n6`  · xy=0,0 wh=175x75 · gear=Disp:style[] · rel→btnScale
  - Image `n3`  · xy=0,0 wh=75x75 · grp=n5 · gear=Color:button
  - RichTextField `title`  · text=缩放 · xy=75,0 wh=100x75 · grp=n5 · gear=Color:button
  - Group `n5`  · xy=0,0 wh=175x75 · rel→btnScale
- Group `groupBtn`  · xy=34,164 wh=345x80 · grp=groupInfos
- TextField `txtViewDesc`  · text=视野缩放 · xy=33,119 wh=34x42 · grp=groupView
- TextInput `inputViewPct`  · text=0.499 · xy=167,119 wh=73x42 · grp=groupView

---

## ComContentText  `d1ov8i`

ctrl: `style`[常规,仅边框,仅纯色背景]
- Graph `n0`  · xy=0,0 wh=167x26 · gear=Disp:style[仅边框] · rel→text
- Graph `n2`  · xy=0,0 wh=167x26 · gear=Disp:style[仅纯色背景] · rel→text
- RichTextField `text`  · xy=0,0 wh=167x26 · rel→

---

## ComContentTextList  `h8cr8k`

ctrl: `style`[常规,仅边框,仅纯色背景]
- Graph `n0`  · xy=0,0 wh=81x26 · gear=Disp:style[仅边框] · rel→listLine
- Graph `n2`  · xy=0,0 wh=81x26 · gear=Disp:style[仅纯色背景] · rel→listLine
- Component `comTitle`  · xy=0,0 wh=167x26 · rel→text,  · ctrl: `style`[常规,仅边框,仅纯色背景]
  - Graph `n0`  · xy=0,0 wh=167x26 · gear=Disp:style[仅边框] · rel→text
  - Graph `n2`  · xy=0,0 wh=167x26 · gear=Disp:style[仅纯色背景] · rel→text
  - RichTextField `text`  · xy=0,0 wh=167x26 · rel→comTitle
- Graph `n4`  · xy=29,34 wh=39x30 · rel→listLine
- List `listLine`  → item: `ui://q47ce0bhd1ov8i`  · xy=30,36 wh=35x26 · rel→

---

## ComCoord  `ncf17j`

ctrl: `del`[显示,隐藏]
- TextField `txtLeftBracket`  · data=text=5836----<autogen-end>---- · xy=0,0 wh=16x42 · grp=groupCoord
- TextInput `inputX`  · text=1111.11 · xy=16,0 wh=85x42 · grp=groupCoord
- TextField `txtComma`  · text=, · xy=101,0 wh=13x42 · grp=groupCoord
- TextInput `inputZ`  · text=1111.11 · xy=114,0 wh=85x42 · grp=groupCoord
- TextField `txtRightBracket`  · data=text=5837----<autogen-end>---- · xy=199,0 wh=16x42 · grp=groupCoord
- Group `groupCoord`  · xy=0,0 wh=215x42 · grp=groupRoot
- Button `btnDelete`  · xy=222,0 wh=40x40 · grp=groupRoot · gear=Disp:del[显示]  · ctrl: `button`[up,down]
  - Image `n3`  · xy=0,0 wh=40x40 · gear=Color:button
- Group `groupRoot`  · xy=0,0 wh=215x42

---

## ComCoordCopyWindow  `p30u8a`

- Component `comBg`  · xy=0,0 wh=400x300 · rel→  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
  - Graph `n6`  · xy=0,0 wh=400x300 · rel→comBg
  - Image `n7`  · xy=0,0 wh=400x300 · grp=n9 · rel→comBg
  - Graph `n8`  · xy=200,55 wh=330x2 · grp=n9 · rel→comBg
  - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
  - Image `n0`  · xy=0,0 wh=400x300 · gear=Disp:bg[] · rel→comBg
  - Button `btnClose`  · xy=323,6 wh=50x50 · gear=Disp:close[显示] · rel→comBg  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
  - TextField `title`  · xy=200,30 wh=85x42 · gear=Disp:title[显示] · rel→comBg
- RichTextField `n5`  · text=坐标导出 · xy=174,14 wh=52x34 · rel→
- RichTextField `txtExport`  · text=(123,123) (234,346) · xy=36,78 wh=324x142 · rel→
- RichTextField `n11`  · text=格式: · xy=39,238 wh=59x34 · grp=n12 · rel→
- ComboBox `comboxFormat`  · title=(123,123) · xy=98,235 wh=120x42 · grp=n12  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=120x42 · gear=Disp:button[up] · rel→comboxFormat
  - Image `n1`  · xy=0,0 wh=120x42 · gear=Disp:button[over] · rel→comboxFormat
  - Image `n2`  · xy=0,0 wh=120x42 · gear=Disp:button[down,selectedOver] · rel→comboxFormat
  - TextField `title`  · text=(123,123) · xy=0,0 wh=120x42 · rel→comboxFormat
- Group `n12`  · xy=39,235 wh=179x42 · grp=n9
- Button `btnExport`  · data=title=1294----<autogen-end>---- · title=导出 · xy=240,235 wh=120x42 · grp=n9  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnExport
  - RichTextField `title`  · text=导出 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnExport
- Group `n9`  · xy=39,235 wh=321x42 · rel→

---

## ComCoordPanel  `t5gh82`

ctrl: `intro`[显示,隐藏] `import`[隐藏,显示] `export`[隐藏,显示]
trans: `introIn` `introOut`
- Graph `graphBg`  · xy=0,0 wh=1279x720 · rel→
- Graph `graphCanvas`  · xy=0,0 wh=1280x720 · rel→
- Graph `introArea`  · xy=0,80 wh=30x567 · rel→,n19
- Image `n15`  · xy=-230,79 wh=200x567 · grp=n19 · rel→n18
- Button `btnFold`  · xy=-36,79 wh=30x80 · grp=n19  · ctrl: `button`[up,down,over] `dir`[左,右]
  - Image `n4`  · xy=0,0 wh=30x80 · rel→btnFold
  - Image `n8`  · xy=15,40 wh=20x40 · gear=Disp:dir[右] · rel→btnFold
  - Image `n11`  · xy=15,40 wh=20x40 · gear=Disp:dir[左] · rel→btnFold
- RichTextField `n17`  · text= 增加: Alt + LM  删除: Alt + RM  移… · xy=-227,84 wh=190x162 · grp=n18
- Button `btnCoord`  · title=网格 · xy=-198,256 wh=124x50 · grp=n18  · ctrl: `button`[up,down] `style`[,]
  - Image `n6`  · xy=0,0 wh=124x50 · gear=Disp:style[] · rel→btnCoord
  - Image `n3`  · xy=0,0 wh=53x50 · grp=n5 · gear=Color:button
  - RichTextField `title`  · text=网格 · xy=53,0 wh=71x50 · grp=n5 · gear=Color:button
  - Group `n5`  · xy=0,0 wh=124x50 · rel→btnCoord
- Button `btnPolygon`  · title=绘制 · xy=-198,316 wh=124x50 · grp=n18  · ctrl: `button`[up,down] `style`[,]
  - Image `n6`  · xy=0,0 wh=124x50 · gear=Disp:style[] · rel→btnPolygon
  - Image `n3`  · xy=0,0 wh=53x50 · grp=n5 · gear=Color:button
  - RichTextField `title`  · text=绘制 · xy=53,0 wh=71x50 · grp=n5 · gear=Color:button
  - Group `n5`  · xy=0,0 wh=124x50 · rel→btnPolygon
- Button `btnClear`  · data=title=5364----<autogen-end>---- · title=清空 · xy=-193,376 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnClear
  - RichTextField `title`  · text=清空 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnClear
- Button `btnUndo`  · title=撤销 · xy=-193,428 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnUndo
  - RichTextField `title`  · text=撤销 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnUndo
- Button `btnRedo`  · title=重做 · xy=-193,480 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnRedo
  - RichTextField `title`  · text=重做 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnRedo
- Button `btnExport`  · data=title=1294----<autogen-end>---- · title=导出 · xy=-193,532 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnExport
  - RichTextField `title`  · text=导出 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnExport
- Button `btnImport`  · title=导入 · xy=-193,584 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnImport
  - RichTextField `title`  · text=导入 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnImport
- Group `n18`  · xy=-227,84 wh=190x542 · grp=n19 · rel→
- Group `n19`  · xy=-230,79 wh=224x567 · rel→
- List `listHistory`  → item: `ui://q47ce0bht5gh83`  · xy=1232,259 wh=147x227 · rel→
- Component `comImport`  · xy=699,305 wh=400x300 · gear=Disp:import[显示]
  - Component `comBg`  · xy=0,0 wh=400x300 · rel→comImport  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
    - Graph `n6`  · xy=0,0 wh=400x300 · rel→comBg
    - Image `n7`  · xy=0,0 wh=400x300 · grp=n9 · rel→comBg
    - Graph `n8`  · xy=200,55 wh=330x2 · grp=n9 · rel→comBg
    - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
    - Image `n0`  · xy=0,0 wh=400x300 · gear=Disp:bg[] · rel→comBg
    - Button `btnClose`  · xy=323,6 wh=50x50 · gear=Disp:close[显示] · rel→comBg  · ctrl: `button`[up,down,over,selectedOver]
      - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
    - TextField `title`  · xy=200,30 wh=85x42 · gear=Disp:title[显示] · rel→comBg
  - RichTextField `n1`  · text=坐标导入 · xy=174,14 wh=52x34 · rel→comImport
  - TextInput `inputCoords`  · text=输入坐标列表, 例 (123,123) (234,346) · xy=36,78 wh=324x142 · rel→comImport
  - Button `btnCoord`  · title=网格 · xy=12,231 wh=124x50 · grp=n5  · ctrl: `button`[up,down] `style`[,]
    - Image `n6`  · xy=0,0 wh=124x50 · gear=Disp:style[] · rel→btnCoord
    - Image `n3`  · xy=0,0 wh=53x50 · grp=n5 · gear=Color:button
    - RichTextField `title`  · text=网格 · xy=53,0 wh=71x50 · grp=n5 · gear=Color:button
    - Group `n5`  · xy=0,0 wh=124x50 · rel→btnCoord
  - Button `btnImport`  · title=导入 · xy=158,240 wh=120x42 · grp=n5  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n3`  · xy=0,0 wh=120x42 · rel→btnImport
    - RichTextField `title`  · text=导入 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnImport
  - Group `n5`  · xy=12,231 wh=266x51 · rel→comImport
- Component `comExport`  · xy=360,222 wh=400x300 · gear=Disp:export[显示]
  - Component `comBg`  · xy=0,0 wh=400x300 · rel→comExport  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
    - Graph `n6`  · xy=0,0 wh=400x300 · rel→comBg
    - Image `n7`  · xy=0,0 wh=400x300 · grp=n9 · rel→comBg
    - Graph `n8`  · xy=200,55 wh=330x2 · grp=n9 · rel→comBg
    - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
    - Image `n0`  · xy=0,0 wh=400x300 · gear=Disp:bg[] · rel→comBg
    - Button `btnClose`  · xy=323,6 wh=50x50 · gear=Disp:close[显示] · rel→comBg  · ctrl: `button`[up,down,over,selectedOver]
      - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
    - TextField `title`  · xy=200,30 wh=85x42 · gear=Disp:title[显示] · rel→comBg
  - RichTextField `n5`  · text=坐标导出 · xy=174,14 wh=52x34 · rel→comExport
  - RichTextField `txtExport`  · text=(123,123) (234,346) · xy=36,78 wh=324x142 · rel→comExport
  - RichTextField `n11`  · text=格式: · xy=39,238 wh=59x34 · grp=n12 · rel→comExport
  - ComboBox `comboxFormat`  · title=(123,123) · xy=98,235 wh=120x42 · grp=n12  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=0,0 wh=120x42 · gear=Disp:button[up] · rel→comboxFormat
    - Image `n1`  · xy=0,0 wh=120x42 · gear=Disp:button[over] · rel→comboxFormat
    - Image `n2`  · xy=0,0 wh=120x42 · gear=Disp:button[down,selectedOver] · rel→comboxFormat
    - TextField `title`  · text=(123,123) · xy=0,0 wh=120x42 · rel→comboxFormat
  - Group `n12`  · xy=39,235 wh=179x42 · grp=n9
  - Button `btnExport`  · data=title=1294----<autogen-end>---- · title=导出 · xy=240,235 wh=120x42 · grp=n9  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n3`  · xy=0,0 wh=120x42 · rel→btnExport
    - RichTextField `title`  · text=导出 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnExport
  - Group `n9`  · xy=39,235 wh=321x42 · rel→comExport
- Button `btnIntersection`  · title=(1111.11,1111.11) · xy=615,607 wh=44x44  · ctrl: `button`[up,down] `style`[,,,] `dir`[上,下,左,右]
  - Image `n3`  · xy=22,22 wh=44x44 · gear=Disp:style[],Color:button · rel→btnIntersection
  - Image `n6`  · xy=22,22 wh=42x42 · gear=Disp:style[],Color:button · rel→btnIntersection
  - Image `n8`  · xy=11,11 wh=20x20 · gear=Disp:style[]
  - Image `n7`  · xy=0,0 wh=44x44 · gear=Disp:style[] · rel→btnIntersection
  - TextField `title`  · text=(1111.11,1111.11) · xy=22,-3 wh=198x42 · gear=Disp:button[down,2],XY:dir,Color:style · rel→btnIntersection

---

## ComCoordPasteWindow  `efka87`

- Component `comBg`  · xy=0,0 wh=400x300 · rel→  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
  - Graph `n6`  · xy=0,0 wh=400x300 · rel→comBg
  - Image `n7`  · xy=0,0 wh=400x300 · grp=n9 · rel→comBg
  - Graph `n8`  · xy=200,55 wh=330x2 · grp=n9 · rel→comBg
  - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
  - Image `n0`  · xy=0,0 wh=400x300 · gear=Disp:bg[] · rel→comBg
  - Button `btnClose`  · xy=323,6 wh=50x50 · gear=Disp:close[显示] · rel→comBg  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
  - TextField `title`  · xy=200,30 wh=85x42 · gear=Disp:title[显示] · rel→comBg
- RichTextField `n1`  · text=坐标导入 · xy=174,14 wh=52x34 · rel→
- TextInput `inputCoords`  · text=输入坐标列表, 例 (123,123) (234,346) · xy=36,78 wh=324x142 · rel→
- Button `btnCoord`  · title=网格 · xy=12,231 wh=124x50 · grp=n5  · ctrl: `button`[up,down] `style`[,]
  - Image `n6`  · xy=0,0 wh=124x50 · gear=Disp:style[] · rel→btnCoord
  - Image `n3`  · xy=0,0 wh=53x50 · grp=n5 · gear=Color:button
  - RichTextField `title`  · text=网格 · xy=53,0 wh=71x50 · grp=n5 · gear=Color:button
  - Group `n5`  · xy=0,0 wh=124x50 · rel→btnCoord
- Button `btnImport`  · title=导入 · xy=158,240 wh=120x42 · grp=n5  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnImport
  - RichTextField `title`  · text=导入 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnImport
- Group `n5`  · xy=12,231 wh=266x51 · rel→

---

## ComCubicCurveIntro  `cuy28j`

- Component `n0`  · xy=0,0 wh=800x600 · rel→  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
  - Graph `n6`  · xy=0,0 wh=800x600 · rel→n0
  - Image `n7`  · xy=0,0 wh=800x600 · grp=n9 · rel→n0
  - Graph `n8`  · xy=400,55 wh=730x2 · grp=n9 · rel→n0
  - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
  - Image `n0`  · xy=0,0 wh=800x600 · gear=Disp:bg[] · rel→n0
  - Button `btnClose`  · xy=723,6 wh=50x50 · gear=Disp:close[显示] · rel→n0  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
  - TextField `title`  · xy=400,30 wh=85x42 · gear=Disp:title[显示] · rel→n0
- RichTextField `text`  · text=1. 设置采样数，移动绿色控制点确定曲线形状。 2. 导出采… · xy=39,81 wh=717x462 · rel→

---

## ComCubicCurvePanel  `u7xc8e`

ctrl: `intro`[显示,隐藏] `export`[隐藏,显示] `rule`[隐藏,显示]
trans: `introIn` `introOut`
- Graph `graphBg`  · xy=0,0 wh=1279x720 · rel→
- Graph `graphCanvas`  · xy=0,0 wh=1280x720 · rel→
- Graph `introArea`  · xy=0,80 wh=30x278 · rel→,n19
- Image `n15`  · xy=-230,79 wh=195x278 · grp=n19 · rel→n18
- Button `btnFold`  · xy=-36,79 wh=30x80 · grp=n19  · ctrl: `button`[up,down,over] `dir`[左,右]
  - Image `n4`  · xy=0,0 wh=30x80 · rel→btnFold
  - Image `n8`  · xy=15,40 wh=20x40 · gear=Disp:dir[右] · rel→btnFold
  - Image `n11`  · xy=15,40 wh=20x40 · gear=Disp:dir[左] · rel→btnFold
- RichTextField `n44`  · text=采样数: · xy=-218,93 wh=87x34 · grp=n45
- TextInput `inputCnt`  · text=2 · xy=-130,93 wh=24x34 · grp=n45
- Group `n45`  · xy=-218,93 wh=128x34 · grp=n18
- Button `btnReset`  · data=title=3388----<autogen-end>---- · title=重置 · xy=-193,137 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnReset
  - RichTextField `title`  · text=重置 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnReset
- Button `btnExport`  · data=title=1294----<autogen-end>---- · title=导出 · xy=-193,189 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnExport
  - RichTextField `title`  · text=导出 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnExport
- Button `btnTest`  · title=测试键 · xy=-193,241 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnTest
  - RichTextField `title`  · text=测试键 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnTest
- Button `btnIntro`  · title=使用说明 · xy=-193,293 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnIntro
  - RichTextField `title`  · text=使用说明 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnIntro
- Group `n18`  · xy=-218,93 wh=145x242 · grp=n19 · rel→
- Group `n19`  · xy=-230,79 wh=224x278 · rel→
- Image `n52`  · xy=316,40 wh=660x670 · grp=n37 · rel→n18
- Graph `graphBgMask`  · xy=392,110 wh=500x500 · grp=n37
- Graph `graphSampleCurve`  · xy=391,110 wh=500x500 · grp=n37
- Graph `graphCurve`  · xy=391,110 wh=500x500 · grp=n37
- RichTextField `n41`  · text=0 · xy=381,605 wh=16x34 · grp=n37
- RichTextField `n42`  · text=1 · xy=881,605 wh=14x34 · grp=n37
- RichTextField `n43`  · text=1 · xy=376,91 wh=14x34 · grp=n37
- Button `btnCPFirst`  · title=(1111.11,1111.11) · xy=825,564 wh=20x20 · grp=n37  · ctrl: `button`[up,down] `style`[,]
  - Image `n9`  · xy=10,10 wh=20x20 · gear=Color:button
  - TextField `title`  · text=(1111.11,1111.11) · xy=10,-3 wh=159x34 · gear=Disp:style[]
  - TextInput `input`  · text=(111,111) · xy=10,-3 wh=88x34 · gear=Disp:style[]
- Button `btnCPLast`  · title=(1111.11,1111.11) · xy=481,156 wh=20x19 · grp=n37  · ctrl: `button`[up,down] `style`[,]
  - Image `n9`  · xy=10,10 wh=20x20 · gear=Color:button
  - TextField `title`  · text=(1111.11,1111.11) · xy=10,-3 wh=159x34 · gear=Disp:style[]
  - TextInput `input`  · text=(111,111) · xy=10,-3 wh=88x34 · gear=Disp:style[]
- Group `n37`  · xy=316,40 wh=660x670 · rel→
- Component `comSampleSlot`  · xy=0,0 wh=0x0
- Component `comExport`  · xy=486,213 wh=400x300 · gear=Disp:export[显示]
  - Component `comBg`  · xy=0,0 wh=400x300 · rel→comExport  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
    - Graph `n6`  · xy=0,0 wh=400x300 · rel→comBg
    - Image `n7`  · xy=0,0 wh=400x300 · grp=n9 · rel→comBg
    - Graph `n8`  · xy=200,55 wh=330x2 · grp=n9 · rel→comBg
    - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
    - Image `n0`  · xy=0,0 wh=400x300 · gear=Disp:bg[] · rel→comBg
    - Button `btnClose`  · xy=323,6 wh=50x50 · gear=Disp:close[显示] · rel→comBg  · ctrl: `button`[up,down,over,selectedOver]
      - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
    - TextField `title`  · xy=200,30 wh=85x42 · gear=Disp:title[显示] · rel→comBg
  - RichTextField `n5`  · text=采样点导出 · xy=174,14 wh=52x34 · rel→comExport
  - List `listDesc`  → item: `ui://q47ce0bhwkf18g`  · xy=36,78 wh=324x142
  - RichTextField `n11`  · text=采样数 · xy=78,238 wh=28x34 · grp=n12 · rel→comExport
  - TextInput `inputCnt`  · text=0.1 · xy=130,238 wh=72x34 · grp=n12
  - Group `n12`  · xy=54,238 wh=148x34 · grp=n9
  - Button `btnExport`  · data=title=1294----<autogen-end>---- · title=导出 · xy=224,235 wh=120x42 · grp=n9  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n3`  · xy=0,0 wh=120x42 · rel→btnExport
    - RichTextField `title`  · text=导出 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnExport
  - Group `n9`  · xy=54,235 wh=290x42 · rel→comExport
- Component `comIntro`  · xy=202,196 wh=832x345 · gear=Disp:rule[显示]
  - Component `n0`  · xy=0,0 wh=832x345 · rel→comIntro  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
    - Graph `n6`  · xy=0,0 wh=832x345 · rel→n0
    - Image `n7`  · xy=0,0 wh=832x345 · grp=n9 · rel→n0
    - Graph `n8`  · xy=416,55 wh=762x2 · grp=n9 · rel→n0
    - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
    - Image `n0`  · xy=0,0 wh=832x345 · gear=Disp:bg[] · rel→n0
    - Button `btnClose`  · xy=755,6 wh=50x50 · gear=Disp:close[显示] · rel→n0  · ctrl: `button`[up,down,over,selectedOver]
      - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
    - TextField `title`  · xy=416,30 wh=85x42 · gear=Disp:title[显示] · rel→n0
  - RichTextField `text`  · text=1. 设置采样数，移动绿色控制点确定曲线形状。 2. 导出采… · xy=39,81 wh=749x207 · rel→comIntro

---

## ComCurvePanel  `eghy88`

ctrl: `intro`[显示,隐藏] `export`[隐藏,显示]
trans: `introIn` `introOut`
- Graph `graphBg`  · xy=0,0 wh=1279x720 · rel→
- Graph `graphCanvas`  · xy=0,0 wh=1280x720 · rel→
- Graph `introArea`  · xy=0,80 wh=30x607 · rel→,n19
- Image `n15`  · xy=-230,79 wh=200x607 · grp=n19 · rel→n18
- Button `btnFold`  · xy=-36,79 wh=30x80 · grp=n19  · ctrl: `button`[up,down,over] `dir`[左,右]
  - Image `n4`  · xy=0,0 wh=30x80 · rel→btnFold
  - Image `n8`  · xy=15,40 wh=20x40 · gear=Disp:dir[右] · rel→btnFold
  - Image `n11`  · xy=15,40 wh=20x40 · gear=Disp:dir[左] · rel→btnFold
- RichTextField `n17`  · text= 移动: Hold LM  撤销: Ctrl + Z  重做… · xy=-227,84 wh=190x98 · grp=n18
- Button `btnCoord`  · title=网格 · xy=-198,192 wh=124x50 · grp=n18  · ctrl: `button`[up,down] `style`[,]
  - Image `n6`  · xy=0,0 wh=124x50 · gear=Disp:style[] · rel→btnCoord
  - Image `n3`  · xy=0,0 wh=53x50 · grp=n5 · gear=Color:button
  - RichTextField `title`  · text=网格 · xy=53,0 wh=71x50 · grp=n5 · gear=Color:button
  - Group `n5`  · xy=0,0 wh=124x50 · rel→btnCoord
- Button `btnSync`  · title=等长 · xy=-193,252 wh=124x50 · grp=n18  · ctrl: `button`[up,down] `style`[,]
  - Image `n6`  · xy=0,0 wh=124x50 · gear=Disp:style[] · rel→btnSync
  - Image `n3`  · xy=0,0 wh=53x50 · grp=n5 · gear=Color:button
  - RichTextField `title`  · text=等长 · xy=53,0 wh=71x50 · grp=n5 · gear=Color:button
  - Group `n5`  · xy=0,0 wh=124x50 · rel→btnSync
- Button `btnReset`  · data=title=3388----<autogen-end>---- · title=重置 · xy=-193,312 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnReset
  - RichTextField `title`  · text=重置 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnReset
- Button `btnAddSeg`  · title=增加段数 · xy=-193,364 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnAddSeg
  - RichTextField `title`  · text=增加段数 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnAddSeg
- Button `btnDelSeg`  · title=减少段数 · xy=-193,416 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnDelSeg
  - RichTextField `title`  · text=减少段数 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnDelSeg
- Button `btnUndo`  · title=撤销 · xy=-193,468 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnUndo
  - RichTextField `title`  · text=撤销 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnUndo
- Button `btnRedo`  · title=重做 · xy=-193,520 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnRedo
  - RichTextField `title`  · text=重做 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnRedo
- Button `btnExport`  · data=title=1294----<autogen-end>---- · title=导出 · xy=-193,572 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnExport
  - RichTextField `title`  · text=导出 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnExport
- Button `btnImport`  · title=导入 · xy=-193,624 wh=120x42 · grp=n18  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnImport
  - RichTextField `title`  · text=导入 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnImport
- Group `n18`  · xy=-227,84 wh=190x582 · grp=n19 · rel→
- Group `n19`  · xy=-230,79 wh=224x607 · rel→
- List `listHistory`  → item: `ui://q47ce0bht5gh83`  · xy=1232,259 wh=147x227 · rel→
- Component `comExport`  · xy=699,305 wh=400x300 · gear=Disp:export[显示]
  - Component `comBg`  · xy=0,0 wh=400x300 · rel→comExport  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
    - Graph `n6`  · xy=0,0 wh=400x300 · rel→comBg
    - Image `n7`  · xy=0,0 wh=400x300 · grp=n9 · rel→comBg
    - Graph `n8`  · xy=200,55 wh=330x2 · grp=n9 · rel→comBg
    - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
    - Image `n0`  · xy=0,0 wh=400x300 · gear=Disp:bg[] · rel→comBg
    - Button `btnClose`  · xy=323,6 wh=50x50 · gear=Disp:close[显示] · rel→comBg  · ctrl: `button`[up,down,over,selectedOver]
      - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
    - TextField `title`  · xy=200,30 wh=85x42 · gear=Disp:title[显示] · rel→comBg
  - RichTextField `n1`  · text=坐标导入 · xy=174,14 wh=52x34 · rel→comExport
  - TextInput `inputCoords`  · text=输入坐标列表, 例 (123,123) (234,346) · xy=36,78 wh=324x142 · rel→comExport
  - Button `btnCoord`  · title=网格 · xy=12,231 wh=124x50 · grp=n5  · ctrl: `button`[up,down] `style`[,]
    - Image `n6`  · xy=0,0 wh=124x50 · gear=Disp:style[] · rel→btnCoord
    - Image `n3`  · xy=0,0 wh=53x50 · grp=n5 · gear=Color:button
    - RichTextField `title`  · text=网格 · xy=53,0 wh=71x50 · grp=n5 · gear=Color:button
    - Group `n5`  · xy=0,0 wh=124x50 · rel→btnCoord
  - Button `btnImport`  · title=导入 · xy=158,240 wh=120x42 · grp=n5  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n3`  · xy=0,0 wh=120x42 · rel→btnImport
    - RichTextField `title`  · text=导入 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnImport
  - Group `n5`  · xy=12,231 wh=266x51 · rel→comExport

---

## ComCurveSamplerExportWindow  `wkf18f`

- Component `comBg`  · xy=0,0 wh=400x300 · rel→  · ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
  - Graph `n6`  · xy=0,0 wh=400x300 · rel→comBg
  - Image `n7`  · xy=0,0 wh=400x300 · grp=n9 · rel→comBg
  - Graph `n8`  · xy=200,55 wh=330x2 · grp=n9 · rel→comBg
  - Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
  - Image `n0`  · xy=0,0 wh=400x300 · gear=Disp:bg[] · rel→comBg
  - Button `btnClose`  · xy=323,6 wh=50x50 · gear=Disp:close[显示] · rel→comBg  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
  - TextField `title`  · xy=200,30 wh=85x42 · gear=Disp:title[显示] · rel→comBg
- RichTextField `n5`  · text=采样点导出 · xy=174,14 wh=52x34 · rel→
- List `listDesc`  → item: `ui://q47ce0bhwkf18g`  · xy=36,78 wh=324x142
- RichTextField `n11`  · text=采样数 · xy=78,238 wh=28x34 · grp=n12 · rel→
- TextInput `inputCnt`  · text=0.1 · xy=130,238 wh=72x34 · grp=n12
- Group `n12`  · xy=54,238 wh=148x34 · grp=n9
- Button `btnExport`  · data=title=1294----<autogen-end>---- · title=导出 · xy=224,235 wh=120x42 · grp=n9  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnExport
  - RichTextField `title`  · text=导出 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnExport
- Group `n9`  · xy=54,235 wh=290x42 · rel→

---

## ComEmptySlot  `7teq7g`

*(no children)*

---

## ComMenu  `h8cr8l`

- Image `n2`  · xy=0,0 wh=160x90 · rel→
- Button `btnCopy`  · title=复制 · xy=20,24 wh=120x42 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnCopy
  - RichTextField `title`  · text=复制 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnCopy

---

## ComTab  `q9717z`

- Graph `n6`  · xy=0,0 wh=800x600 · rel→
- Image `n0`  · xy=0,0 wh=800x600 · rel→
- Graph `touchArea`  · xy=0,0 wh=800x50 · rel→
- Graph `line`  · xy=50,50 wh=700x3 · rel→
- RichTextField `title`  · text=@标题 · xy=400,25 wh=69x34 · rel→
- List `listInfo`  · xy=20,60 wh=760x515 · rel→

---

## ComText  `t5gh83`

- RichTextField `text`  · text=@文本 · xy=0,0 wh=69x34

---

## ComTextLimitWidth  `wkf18g`

- RichTextField `text`  · text=@文本 · xy=0,0 wh=69x34 · rel→

---

## ComWindowBase  `7teq78`

ctrl: `close`[显示,隐藏] `bg`[,] `title`[显示,隐藏]
- Graph `n6`  · xy=0,0 wh=800x600 · rel→
- Image `n7`  · xy=0,0 wh=800x600 · grp=n9 · rel→
- Graph `n8`  · xy=400,55 wh=730x2 · grp=n9 · rel→
- Group `n9`  · xy=0,0 wh=800x600 · gear=Disp:bg[]
- Image `n0`  · xy=0,0 wh=800x600 · gear=Disp:bg[] · rel→
- Button `btnClose`  · xy=723,6 wh=50x50 · gear=Disp:close[显示] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n4`  · xy=0,0 wh=50x50 · gear=Color:button · rel→btnClose
- TextField `title`  · xy=400,30 wh=85x42 · gear=Disp:title[显示] · rel→

---

## Main  `7teq6r`

ctrl: `menu`[显示,隐藏]
trans: `in` `out` `menuIn` `menuOut`
- Graph `menuArea`  · xy=640,0 wh=630x44 · rel→groupMenu,
- Image `n19`  · xy=640,-48 wh=630x46 · grp=groupMenu · rel→listMenu
- List `listMenu`  → item: `ui://q47ce0bh7teq7e`  · xy=640,-46 wh=620x40 · grp=groupMenu
- Group `groupMenu`  · xy=325,-48 wh=630x46 · rel→
- Component `comSubParent`  · xy=0,0 wh=0x0
- Button `btnBack`  · data=title=1276----<autogen-end>---- · title=返回 · xy=0,0 wh=120x42 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x42 · rel→btnBack
  - RichTextField `title`  · text=返回 · xy=0,0 wh=120x42 · gear=Color:button · rel→btnBack

---

