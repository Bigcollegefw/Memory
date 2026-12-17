---
project: gvg
date: 2026-10-21
seasons: 地图替换(全部赛季 gvg 副本 + base)；指令框/拖拽仅 s5
description: GVG 换 battle_102 地图 + 场景内 wiz 指令输入框 + 部队拖拽下令（单选）+ 协议接通验证
related_projects:
  - project_gvg
---

# 跨服GVG联赛 (s5 联调) - 换图 / 场景指令框 / 拖拽下令

## 本次任务

1. GVG 战场地图从临时复用的乌巢 `instance_109` 换成 GVG 专用图 `battle_102`
2. 在 GVG 场景内加一个和主界面左下 `groupWizard` 一样的 wiz 指令输入框（MAIN_UI 在 GVG 被隐藏）
3. 验证 `s_gvg_fmove` / `s_gvg_fattf` 已接通，并加拖拽下令（当前单选，多选后续加）
4. 排查/修正拖拽落点表现（区域高亮 → 落点特效）

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | base/module/scene/worldSceneMapMgr.lua | `SCENE_RES[GVG_SCENE].assetFunc` → `assets/res/scene/map/battle_102/battle_102.asset` |
| 改 | s1/s3/s5/s6/s7/s8/s9/s1001 的 module/gvg/scene.lua（8 份） | 地图边界 `minx/minz/maxx/maxz` → 0/0/249415/288000；`xmaxTileCnt=144/zmaxTileCnt=192` 不变 |
| 新建 | s5/module/gvg/cmdInput.lua | `GVG_CMD_INPUT`：场景内 wiz 指令输入框 |
| 改 | s5/module/gvg/scene.lua | `__init__` 调 `GVG_CMD_INPUT.show()`、`reloadTouchHandler`；`release` 调 `GVG_CMD_INPUT.hide()`；`onClickWorld` 打 eid；`collectSelectedTroops` 返回 fid 数组 |
| 改 | s5/module/global.lua | 注册 `GVG_CMD_INPUT` / `GVG_TROOP_DISPATCH_VIEW` / `GVG_TROOP_DISPATCH` / `GVG_SCENE_TOUCH_HANDLER` |
| 改 | s5/panel/GMTools.lua | 点指令行优先 `GVG_CMD_INPUT.setText(cmd.cmd)`，回退主界面 `txtWizard` |
| 新建 | s5/module/gvg/troopDispatchView.lua | 拖拽箭头线（ANI_LINE）+ 落点特效（DATA_EFFECT 20109） |
| 新建 | s5/module/gvg/troopDispatch.lua | 拖拽状态机：起拖/拖拽/松手判定/下发协议/取消 |
| 新建 | s5/module/gvg/gvgSceneTouchHandler.lua | 场景触摸处理：镜头拖动/双指缩放 + 己方部队起拖 |

## 关键决策

### 地图边界用 battle_102 的 3x3 区域全图

- **选了**: `minx=0, minz=0, maxx=249415, maxz=288000`
- **原因**: 解包 `Assets/StreamingAssets/assets/res/scene/map/battle_102.b`（UnityPy 读 MonoBehaviour）得到 `MapData.areaSize=(3,3)`；`AreaHexSize=(48,64)` → 3×3 = 144×192 格，正好等于现有 `xmaxTileCnt/zmaxTileCnt` 与服务端 `GVGX_MAX/GVGZ_MAX`；世界尺寸 3×831.38 × 3×960 → srv 249415×288000，与同为 3x3 的 `level_101`（lynbScene/base.lua:17-20 用 0/0/249415/288000）完全一致
- **没选**: 保留乌巢的 `71400/87800/178000/207300`（那是乌巢在 3x3 图里用的一小块；服务端 gvg 坐标如 224300/229500 会落在范围外被剔除）

### 指令框用纯 Lua 动态建 UI，不改 FGUI 包

- **选了**: `UI_COMPONENT.clsGComponent` 容器 + `FGUI_NODE_BASE.createGraph` 背景 + `UI_INPUT_TEXT.clsGTextInput` 输入 + `FGUI_HELPER.createObject("Common","Button_Special1_blue")` 按钮，挂 `LAYER_TOP_QC_TEST`
- **原因**: 主界面 `groupWizard` 是 Main 组件内嵌的 Group，不是独立组件，取不出来；动态创建不需要 UI/美术改包
- **门禁**: `GAME_CONFIG.SHOW_TEST_BTN or FUNCLIB.isTestEnv()`，与主界面指令框同一套开关
- **空输入行为**: 点「指令」或回车时若输入为空/纯空格 → `PANEL.tryCreate(nil, "GM_TOOLS")` 直接打开指令集（省去手敲 help）

### 拖拽先做单选，接口按列表设计

- **选了**: 触摸按下命中任意己方部队就起拖；`setChosenEntity` 接收 eid 数组（当前只传 1 个）
- **原因**: 用户/策划确认：多选交互要类似大地图部队操作，但 GVG 暂时没有对应的部队列表面板 UI，先单选，后续再扩
- **没选**: 框选 / 连点累加 / 全选按钮（都需要额外 UI 或与镜头拖动冲突）

### 落点表现用 20109 特效，不是 highlight.prefab

- **选了**: `DATA_EFFECT.getEffectPath(20109)` 的落点特效（与大地图 `troopDispatch/troopDispatchView.lua:151`、乌巢 `wuchao/troopDispatchView.lua:135` 一致）
- **原因**: 三个 view 里都有 `createGrids()` 创建 `assets/res/common/prefab/highlight.prefab`（GroundDecal，Hexagonal，`range=0` 只亮当前格）→ 那是**区域高亮**；全项目没有任何 `createGrids` 调用点 = 死代码。第一版移植误搬，导致落点显示成六边形区域
- **没选**: `highlight.prefab` 区域高亮（视觉不对，且是死代码）

## 可复用模式

### 场景内独立调试输入框（不改 FGUI 包）

```lua
_rootNode = UI_COMPONENT.clsGComponent:New()
_rootNode:setXY(x, FairyGUI.GRoot.inst.height - BAR_H - MARGIN_Y)
GAME_UI_LAYOUT.getUiLayoutZOrderNode(CONST.LAYER_TOP_QC_TEST):addChild(_rootNode)

_bg = FGUI_NODE_BASE.createGraph()
_bg:drawRect(w, h, 0, Color(0,0,0,0), Color(0,0,0,0.6))
_bg:setTouchable(false)

_input = UI_INPUT_TEXT.clsGTextInput:New()
_input:setSingleLine(true); _input:setColor(Color.white); _input:setFontSize(19)
_input:setPrompText("..."); _input:setSubmitFunc(doSend)

_btn = FGUI_HELPER.createObject("Common", "Button_Special1_blue")
_btn:setTitle("指令"); _btn:setTouchUpFunc(doSend)
```

**释放铁律**：`child:release()` / `root:removeFromParent()` / `root:release()` 即可——`clsNode:release()` → 基类 `release()` 会调 `removeRootUd()`，fguiNode 的 `removeRootUd` 里已经 `dispose()` 并把 `_rootUd` 置 nil；**再手动 `dispose()` 会因 `_rootUd == nil` 报错**。

### 场景拖拽下令移植（乌巢 → GVG）

- 三件套：`*SceneTouchHandler`（触摸/镜头/缩放）+ `troopDispatch`（状态机）+ `troopDispatchView`（箭头线/落点）
- 触摸处理：`onTouchDown` 用 `findSelfForce`（先 `isFightIconClickOn`，再 `isClickOn`）找己方部队 → `setChosenEntity({eid})` → `handleTouchDownMsg`；`onTouchMove` 中 `isDispatching()` 时才走 `handleTouchMoveMsg`（创建/更新线，屏幕位移 > 50px 才建线），否则走 `TOUCH_FOLLOW_HANDLER` 镜头跟随；`onTouchUp` 先 `handleTouchUpMsg` 再 `cancelDispatch`，未移动时才触发 `_onClickFunc`（= scene:onClickWorld，保持点选/菜单）
- 松手判定：起点格 == 终点格 → 视为点击；落在敌方部队 → `s_gvg_fattf(eids, tarEid)`；落在空地 → 障碍(land/water)不下发，否则 `scene:tryMoveForce(srvx, srvz, eids)`；落在友军 → 按空地处理
- 起拖时同步 `GVG_LIB.trySelectTroop(eid)` 让部队高亮；单点行军模式（`SINGLE_OPER_MGR.isOpenAndSingleMode()`）下不起拖

## 注意事项

- `c_switch_scene` 是**响应包**：客户端只有走 `DATA_CENTER.reqSwitchScene`（内部 `CONTROL_FLOW_MGR.imptReq` 注册一次性监听）时才会消费；服务端 GM 主动推的 `c_switch_scene` 会被丢弃。`____Maker.c_switch_scene --> ...` 只是 `globalProtocolMessageDispatch` 里的解码打印（先打 hook 再查 `for_maker`），不代表有处理函数
- GVG 只导出了 `s_gvg_fmove` / `s_gvg_fattf`（s5 netpconf），`s_gvg_caution_move` 没有 pto/导出；空地菜单的「警戒行军」按钮点击会 nil 调用（服务端后续会补，暂不处理）
- `collectSelectedTroops` 是**场景基类通用接口**（单点行军模式用），约定返回 **fid 数组**（主场景 `TROOP_SELECT_MGR`、乌巢 `getAllSelectedTroop` 都返回 ids）；GVG 早期返回 `{ent}` 会导致 `s_gvg_fmove` 的 string 数组参数打包错误
- Lua 语法坑：函数引用要写 `ent.isClickOn and ent:isClickOn(...)`；写成 `ent:isClickOn and ...`（冒号无参）会报 `function arguments expected near 'and'`
- 拖拽落点的一格判定用 `scene:getHitEntitys`，双方部队重叠时可能取到友军（会当空地移动）；乌巢用「取优先级最高实体」细化，GVG 暂未做
- 乌巢的 `WUCHAO_TROOP_DISPATCH_TIPS` 距离提示面板 GVG 没有对应 UI，未移植

## 协议/联调

| 项 | 结论 |
|---|---|
| `s_gvg_fmove(flist, gx, gz)` | s5 netpconf id 2043；`flist` 是 `{"flist","string",0}` → 第三位 0 = 数组参数（C# `fcall_array_arg`），传 Lua 表正确；调用点 scene.lua `tryMoveForce` |
| `s_gvg_fattf(flist, tarfid)` | s5 netpconf（exec 行 47989）；`tarfid` 是 string，`entityId` 在 `gvg_uforce_info.tbl` 也是 string；调用点 gvgForce.lua:280（菜单）、troopDispatch.lua（拖拽） |
| 表现回包 | 移动 `c_rts_troop_pos`（base force.lua 已挂 for_maker）；攻击 `c_force_att_act` / `c_force_hp_change` |
| 选中 | 纯客户端（`GVG_LIB.trySelectTroop` → 广播 OnGvgTroopSelected/UnSelected → 实体 updateSelected/onSelect 高亮），无协议 |
| 拖拽 | 纯客户端，松手复用上面两个协议，无新协议 |

### 联调测试方法

1. F10 → qcdata → gvg▼ →「进入gvg场景」
2. F11 → 勾「完整Caller」「完整Maker」
3. 点己方部队 → 高亮；点空地 → 菜单「行军」→ 日志 `for_caller.s_gvg_fmove({eid}, gx, gz)`
4. 选中己方后点敌方 → 菜单「攻击」→ `for_caller.s_gvg_fattf({己方eid}, 敌方eid)`
5. 按住己方部队拖到空地/敌方 → 拖拽线 + 落点特效 → 松手发对应协议
6. 轻点（不拖）仍是点选+菜单；从空地拖动是镜头平移；双指缩放

## 关联文件

| 角色 | 路径 |
|------|------|
| 新指令框 | s5/module/gvg/cmdInput.lua |
| 新拖拽三件套 | s5/module/gvg/{troopDispatch,troopDispatchView,gvgSceneTouchHandler}.lua |
| 场景接线 | s5/module/gvg/scene.lua |
| 地图资源映射 | base/module/scene/worldSceneMapMgr.lua |
| 地图边界 | s1/s3/s5~s9/s1001 module/gvg/scene.lua 头部常量 |
| 拖拽参考 | s5/module/wuchao/{troopDispatch,troopDispatchView,wuchaoSceneTouchHandler}.lua |
| 主界面指令框 | s1/panel/main/MainUI.lua（initWiz/setWizVisible/setCmdInputTxt）+ Main 包 groupWizard |
| 指令集面板 | s5/panel/GMTools.lua（GM_TOOLS） |
| 协议 | s5/common/protocol/gvg_war/s_gvg_fmove.pto / s_gvg_fattf.pto；tbl/gvg_uforce_info.tbl |
| 地图 bundle | Assets/StreamingAssets/assets/res/scene/map/battle_102.b |

## 已知事实

- 解包地图 bundle 用的 UnityPy 是临时 `pip install --target` 到系统临时目录读取的，读完已删除，项目内没有新增依赖
- `GVG_LIB` 的选择仍是模块级单值 `_selectedFid`，跨场景不主动清空；实体释放时 `entMgr.onRecvEvent` 会 `clearSelected()`
- `cmdInput.doSend` 发送后**不自动清空输入框**（当前代码如此），点「指令」重发同一条指令可直接回车
