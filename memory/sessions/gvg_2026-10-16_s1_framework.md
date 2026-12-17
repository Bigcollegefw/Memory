---
project: gvg
date: 2026-10-16
seasons: 仅 s1（base 共享文件有少量接入点）
description: 参照乌巢搭建 GVG 战场客户端框架（场景/实体/协议）+ 补齐场景接入配置 + gvg_war 战队协议调试指令
related_projects: []
---

# GVG (仅 s1) - 战场框架搭建 + 战队协议调试

## 本次任务

在 2026_09_24_gvg 分支参照 `s1/module/wuchao`（乌巢）搭建 GVG 客户端框架：进出 GVG 场景（真实切场景请求）、部队刷出/移动/攻击/警戒移动四个功能骨架、qcdata 调试指令、gvg_war 战队协议（19 对）联调指令。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 新建 | s1/module/gvg/gvgLibrary.lua | GVG_LIB：事件总线(HOOK OnGvgEvent)、单选状态、getter、进出对局入口 |
| 新建 | s1/module/gvg/mgr.lua | GVG_MGR：recordPrevScene/recoverPrevScene、tryEnter/tryExitGameplay |
| 新建 | s1/module/gvg/gameplay.lua | GVG_GAME：根节点 gvg_gameplay、entMgr 生命周期、drainPendingList |
| 新建 | s1/module/gvg/entMgr.lua | GVG_ENT_MGR：c_flush_gvgforce→建实体，pendingList 缓存加载窗口数据 |
| 新建 | s1/module/gvg/scene.lua | GVG_SCENE(857行)：空地菜单行军/警戒行军、地图装饰、重连 |
| 新建 | s1/module/gvg/entity/gvgForce.lua | EGVG_FORCE：兵模型/名字血条/选中/攻击菜单，精简自 wuchaoForce |
| 新建 | s1/module/gvg/debug.lua | GVG_DEBUG：gvg_war 19 对协议发送+回包打印 |
| 修改 | base/module/const.lua | SCENE_TYPE.GVG_SCENE=11（客户端层类型） |
| 修改 | s1/common/const.lua | GVG_SCENE=1014（服务端已同步对齐）；ETYPE_GVGFORCE=218+8表、NO_SAVE_SCENE 客户端补（会被同步冲） |
| 修改 | base/module/hook/normalHook.lua | HookType 追加 "OnGvgEvent" |
| 修改 | base/module/scene/worldSceneMapMgr.lua | SCENE_RES[11]→instance_109.asset（临时复用乌巢地图） |
| 修改 | s1/module/funclib.lua | CLIENT_TO_SRV_SCENE_TYPE[11]=1014 |
| 修改 | s1/module/scene/mgr.lua | SCENE_FACTORY[1014]、closeCurScene GVG 出口、enterGvgScene、ENTER_CONF |
| 修改 | s1/module/sceneCamera/cameraHandler.lua | ROT_CONF[GVG_SCENE]（必加，无兜底缩放即崩） |
| 修改 | s1/module/line/line.lua | TARGET_ICON_UPDATE[GVG_SCENE] |
| 修改 | s1/module/jumpLibrary.lua | jumpToScene 加 GVG 分支→SCENE_MGR.enterGvgScene |
| 修改 | s1/panel/loading/sceneSwitchLoad.lua | DELAY_CONF[1014]=0.5 |
| 修改 | s1/module/global.lua | 7 条注册；GVG_SCENE 必须在 SCENE_MGR(约466行)之前 |
| 修改 | base/module/debug/qcdata.lua | gvg▼ 子页：进/出场景 + 19 个协议调试按钮 |

## 关键决策

### sceneType 用独立新值 1014
- **选了**: 双端新增 `GVG_SCENE = 1014`，SCENE_FACTORY 直接映射
- **原因**: 独立 factory 项让 c_switch_scene 回 1014 能正确重建 GVG 场景（复用 1005 做不到，重连会建成乌巢）
- **没选**: 复用服务端 WUCHAO_SCENE=1005（c_switch_scene 回包建错场景模块）；复用 1013 逐鹿值（s1 无逐鹿逻辑、值冲突语义差，用户最终否决）

### 场景类型两层结构（本框架的核心机制）
- 切场景链（switchToScene/SCENE_FACTORY/reqSwitchScene/c_switch_scene 回包）用**服务端类型** 1014
- 场景对象与地图资源用**客户端类型** 11：`loadAssets` 用 `scene:getSceneType()` 查 `SCENE_RES`（base worldSceneMapMgr.lua:230）
- 映射只在 funclib `convClientSceneTypeToSrv` 一处

### ETYPE_GVGFORCE=218 新增，不复用乌巢 83
- **选了**: 新值 218 + 八张通用表紧挨 wuchao 条目同值补齐（ETYPE_TO_SCENE/ETYPE_DIR=1500/ETYPE2SIZE/NEED_CAL_POS_ETBL/ETYPE_LINE_SIGHT=LINE_WUCHAO_SIGHT/CAN_SW_TAUNT_ST/CAN_SW_PROVOKE_ST/VALID_AOE_ETYPE）
- **原因**: 用户明确要求不复用；同值补齐保证通用系统行为与乌巢部队一致
- **没选**: 复用 ETYPE_WUCHAOFORCE(83)（织在 9 处通用表里，复用零改动但不被接受）

### 操作方式：点击菜单式单选
- 点己方部队选中→点空地出「行军/警戒行军」菜单（ORDER_MENU_TOWARD/ORDER_MENU_FORCE_TOWARD_ATT）→点敌方部队出「攻击」菜单(s_gvg_fattf)
- **没选**: 复制拖拽调度（troopDispatch/touchHandler/selectionMgr，工作量大）；不做选中直接全队下令
- 菜单按钮出现条件 = `clsObject.isValid(GVG_LIB.getGameplay()) and 选中fid`（gameplay 对象存在≈在对局内）

### gameplay 提前创建 + entMgr pendingList
- GVG_MGR.tryEnterGameplay 在 switchToScene **之前** `GVG_GAME.clsGamePlay:New()`（注册 c_flush_gvgforce 监听）
- doSwitch 里 SCENE_SWITCH_LOAD 面板后 `LUA_TIMER.callOnce(onRun, 0.1)` 才 createScene——这 0.1s 窗口内到达的 flush 由 entMgr 缓存进 `_pendingList`，gameplay:start() 里 `drainPendingList()` 补刷
- wuchao 无此问题（其部队走 s_req_wuchao_force 拉模式；GVG 四协议是纯推送）

## 可复用模式

### 新玩法场景接入 checklist（本次完整实践，按序）
1. base/module/const.lua `SCENE_TYPE` 加客户端值（如 11）
2. s1/common/const.lua `SCENE_TYPE` 加服务端值（1014，需服务端同步）+ `NO_SAVE_SCENE`
3. s1/module/funclib.lua `CLIENT_TO_SRV_SCENE_TYPE` 加映射
4. base/module/scene/worldSceneMapMgr.lua `SCENE_RES` 加地图条目
5. s1/module/scene/mgr.lua：SCENE_FACTORY + closeCurScene 出口 + enterXxxScene + ENTER_CONF 四处
6. s1/module/sceneCamera/cameraHandler.lua `ROT_CONF` —— **必加**：`getScaleInfo` 直接 `ROT_CONF[sceneType]` 解引用无兜底，缺了缩放即崩
7. s1/module/line/line.lua `TARGET_ICON_UPDATE`（行军线目标图标）
8. s1/module/jumpLibrary.lua `jumpToScene` 分支
9. s1/panel/loading/sceneSwitchLoad.lua `DELAY_CONF`
10. s1/module/global.lua 注册；**场景模块必须在 SCENE_MGR 注册行之前**（SCENE_FACTORY 字面量加载期引用，lazy 代理注册时即挂 _G 所以顺序可行，但要在前）
11. base/module/hook/normalHook.lua 加模块事件 Hook（如 OnGvgEvent）
12. 新实体类型：s1/common/const.lua ETYPE + 八张通用表同值补齐

**排查遗漏配置的方法**：正向 grep `CONST.SCENE_TYPE.WUCHAO_SCENE` / `SCENE_TYPE.WUCHAO_SCENE` 全命中点 + 反向用最新接入的 MYSTIC_DOOR 交叉验证（它出现的表=新场景必加集合）。

### baseWorldScene 抽象方法
`s1/module/scene/baseWorldScene.lua:14` `addEntity` 是 assert(false) 抽象方法——子场景必须实现（通用实体释放路径 scene/entity/base.lua:2143 会调 `tryRemoveEntity`，基类有实现；addEntity 无）。wuchao 场景的 addEntity/moveEntity/tryRemoveEntity 网格维护三件套可直接照抄。

### 协议调试模块模式（无 UI 阶段联调）
`GVG_DEBUG`（s1/module/gvg/debug.lua）：模块级 `EVENT_HANDLER.createHandler()` 常驻 registerNetEvent 所有 c_* 回包打印（TELLME+print）；qcdata 按钮闭包用 `qc_util.get_choice(func, tips, default)` 收参调发送函数；bool 用 "1"/"0" 转换，列表参数逗号分割 gmatch。

## 注意事项

- **s1/common/const.lua 是服务端同步文件，客户端本地新增会被同步冲掉**：ETYPE_GVGFORCE+8表、NO_SAVE_SCENE 条目已被冲过两次（10/10、10/12 后各一次），每次服务端同步后需重补；长期解法是让服务端把这几条加进服务端 const。GVG_SCENE=1014 服务端已自加故稳定。服务端同步还带过 `GVG_SCENE={GVGX_MAX=144,GVGZ_MAX=192}`（格子上限，与场景代码一致）
- **战斗四协议未导出**：c_flush_gvgforce/s_gvg_fmove/s_gvg_caution_move/s_gvg_fattf 不在 netpconf（gvg_war 目录只有 19 对战队管理协议）；客户端代码已按 wuchao 结构引用协议名，导出前点菜单发协议会报协议未注册
- gvg_war 19 对协议功能：查询(req_stage/base/list/team/memlist/apply/invite)、操作(create/dismiss/quit/rename/invite/kick/transfer/set_starter/apply/reply_apply/reply_invite，均回 state 码)、推送(sync_team 全量同步/invite_changed 变化信号)；tbl 四张 gvg_team_info/gvg_member_info(含 starter 首发)/gvg_apply_info/gvg_invite_info
- **联调现状(10/12)**：F10「进入gvg场景」→ s_req_srv_time + s_switch_scene(1014,"0308029") 正确发出（reqSwitchScene 里 dataCenter.lua:1156 校时、1170 imptReq）→ 服务端不回 c_switch_scene 且断连踢线（客户端弹断开连接→自动重登拉 s_req_season_pool 等基础数据批）。服务端对 1014 的场景处理未实现或报错；正确拒绝方式应回 c_switch_scene(0)
- 调试开关：GVG_LIB.bShowLog=true 开 gvg 模块日志；F10 qc 面板 gvg▼ 页；协议监听打印用 qc_util 的 hook 功能
- GVG 地图临时用乌巢 instance_109；换正式地图改 worldSceneMapMgr SCENE_RES 的 assetFunc 路径 + gvg/scene.lua 头部边界常量（minx=71400/maxx=178000/minz=87800/maxz=207300、xmaxTileCnt=144/zmaxTileCnt=192）

## 关联文件

| 角色 | 路径 |
|------|------|
| 参考模块(乌巢) | s1/module/wuchao/（mgr/gameplay/scene/entMgr/wuchaoForce/wuchaoLibrary） |
| 实体基类 | s1/module/scene/entity/base.lua(EBASE)/baseForce.lua/forceUtils.lua |
| 场景基类 | s1/module/scene/baseScene.lua / baseWorldScene.lua |
| 切场景链 | s1/module/scene/mgr.lua + s1/module/data/dataCenter.lua:1108-1171 |
| 协议注册 | base/initnetwork.lua（for_caller 元表/real_for_caller）+ s1/common/protocol/netpconf.lua |
| gvg_war 协议 | s1/common/protocol/gvg_war/*.pto + tbl/gvg_*.tbl |

## 已知问题

- s1/common/const.lua 中 ETYPE_GVGFORCE 与 NO_SAVE_SCENE 的 GVG 条目在服务端每次同步后消失（已发生多次）。**项目决定（2026-10-16）：等服务端在其 const 中补齐维护，客户端不再重补**——在这些条目就位前，进 GVG 场景刷部队会因 ETYPE_GVGFORCE 为 nil 出错，战队协议调试不受影响
- 客户端进入 GVG 场景依赖服务端实现 sceneType=1014 的 s_switch_scene 处理；服务端未实现前表现为发包后断连（见"联调现状"）
