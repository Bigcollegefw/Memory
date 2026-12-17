---
project: gvg
date: 2026-12-17
seasons: 仅 s5（分支 2026_09_24_gvg）
description: GVG 部曲交换页/获取池接入 accessState=未完成编队 与编队完整性口径修复（isMyForceComplete 上移 GVG_DATA、可操控次数 X/Y 分母、btnChange 显形排查、depositState/entryState 占位条目判断）
related_projects:
  - project_gvg
  - project_fgui_package
---

# GVG 局外部曲交换 —— 未完成编队态与编队完整性口径 (仅 s5)

## 本次任务
策划给 `GVGCommissionControlPanel.accessState` 加了第 3 页「未完成编队(2)」：接入 Lua 挡住未编满 5 队玩家进入获取池、修可获取操控次数显示（分母/0/0）、修 `depositState`/`entryState` 数条数判断漏掉空占位条目的问题、排查测试报的「收到部曲行更换按钮不显示」。

## 改动文件（均未进游戏运行验证，只有 Lua 5.1 语法检查 + 静态/bytes 核对）
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | s5/panel/gvg/GVGPreparation.lua | `ACCESS_STATE.UNFINISHED=2`；refresh 按 `isRosterLocked → isMyForceComplete → VIEW` 三级切 accessState，状态2时 credits/maxCredits 强制 0；`txtClaimCredits` 改 `可获取操控次数：X/Y`；`depositState.LACK_FORCE` 改 `not mgr:isMyForceComplete()`；原局部函数 isMyForceComplete 删除（上移到 GVG_DATA） |
| 改 | s5/panel/gvg/gvgDataMgr.lua | 顶部 `local IDX_2_POS = TROOP_EDIT_PROXY.IDX_2_POS`；新增 `getHoldForceCnt()`（非 isTrusted 且 `#heroList>=3` 才算持有）、`isMyForceComplete()`（`#my_force >= Const[5]` 且每队 `#heroList >= #IDX_2_POS`）、`getClaimCreditsMax()`（`max(0, Const[5] − getHoldForceCnt())`）；`getClaimCredits()` 改为复用 getHoldForceCnt |
| 改 | s5/panel/gvg/GVGCommissionPool.lua | `refreshCounts` 分母从 `maxForce` 改 `getClaimCreditsMax()`：`已操控#agent/Y`、`可获取credits/Y` |
| 改 | s5/panel/gvg/GVGHomePage.lua | `entryState=4`（主力未编队）条件从 `#getMyForceList() < Const[5]` 改 `not gvgData:isMyForceComplete()` |

## 关键事实与决策

### 服务端 `my_force` 是固定 5 条槽位，含空占位条目
测试截图实证：玩家只编 1 队，`accessState` 的逐队检查判定不完整（显示「请先完成自身编队」），但 `#getMyForceList() < 5` 不成立（落进 depositState OK 可交换）。所以**任何只数 `#my_force` 条数的判断都会失效**，必须逐队查 `#heroList >= 3`。涉及三处：accessState、depositState.LACK_FORCE、GVGHomePage.entryState=4；名额公式 getHoldForceCnt 也按有效部曲口径过滤空占位。

### 「完成编队」口径（用户给定）
编满 5 队（Const[5]）且每队 `#heroList >= 3`（`#IDX_2_POS`）。`my_force` 含已交换出去的队（isTrusted=true，本身必是 3 将），所以已投放玩家照样算完整。

### accessState 三级优先级
1. `stage < MATCH`（`not isRosterLocked()`）→ `NOT_LOCKED(1)`，优先于编队判断（UI gearText 默认「名单锁定后开放」）
2. 已锁定但 `not isMyForceComplete()` → `UNFINISHED(2)`「请先完成自身编队」
3. 其余 → `VIEW(0)`

`GVGCommissionControlPanel.xml` 状态 2 齿轮：`btnGoPool` gearLook pages 1,2 置灰不可摸（获取池全工程唯一入口 = GVGPreparation.lua 的 btnGoPool）；`txtAccessReason` gearDisplay pages 1,2,3 + gearText pages2「请先完成自身编队」；`btnReturnAll` gearLook 只限 page1，状态 2 仍可归还。txtClaimCredits 无任何 accessState 齿轮（全状态显示）。

### 可操控次数显示口径：X/Y
- 上限 `Y = getClaimCreditsMax() = max(0, Const[5] − 有效未交换部曲数)`
- `X = getClaimCredits() = max(0, Const[5] − 有效未交换部曲数 − #agent)`
- 恒等 `已操控数 + 可获取次数 = Y`：5 队未换出 → 0/0；换出1队未领 → 可获取 1/1、已操控 0/1；已领 → 0/1、1/1
- 需求文档 line 168「操控次数分母随交换出去数变化（一换一）」
- accessState=2 时左侧 `txtClaimCredits` 强制 `0/0`（用户定：状态2 显示 0）；`GVGCommissionControlPanel` 与 `GVGCommissionPool` 两处都改成 X/Y 格式
- `getHoldForceCnt` 按有效部曲口径：非 isTrusted 且 heroList>=3；只编 1 队时 getClaimCredits/Max 得 4/4（名单未锁定态会显示），状态 2 下仍被强制覆盖为 0/0

### btnChange 不显示 bug（测试截图）——旧运行时包问题
控制链：
- Lua `agentRowRenderer`：`sLev = DATA_SOLDIER.getSLvByType(info.soldierType)`；`item:setControllerIndex("HaveChange", sLev >= CONST.UNLOCK_SP_LV and 1 or 0)`（UNLOCK_SP_LV=3，s5/module/const.lua:793，经 extendImport 合并进 CONST）；`iconChange.visible = false`；`returnState = RETURN_STATE.OK(0)`
- `GVGExchangeReceivedRow.xml`：btnChange `gearDisplay HaveChange=1` + `gearDisplay2 returnState=0 condition=0`（AND）→ 显示 = 等级≥3 且 returnState=0
- 5阶虎豹骑：sType=4105，Lv=5（autocode/Soldier.lua Name=76045）→ HaveChange=1，应显示
- 根因：12-16 15:24 前（r412934 及以前）btnChange 节点带 `visible="false" touchable="false"` 且无 gearDisplay2；FGUI 两层开关下 XML visible=false 不会因齿轮变可见，Lua 又从未对 btnChange setVisible(true)，所以永不可见
- 策划 yang.chen r412935（12-16 15:24）删掉 visible=false/touchable=false 并加 gearDisplay2；客户端包 r412966（15:46）同步。解析当前运行时 `guiTemplate/GVGLeagueTeam/GVGLeagueTeam_fui.bytes` 确认：btnChange vis=True touch=True，Disp HaveChange[1] + Disp2 returnState[0]。旧客户端包+旧 Lua（截图里「可获取操控次数：0」无 /Y 也说明是旧包）才会复现。

## 可复用模式

### 解析运行时 fui.bytes 看子节点齿轮
脚本 `D:\tmp\gvg_row_gear_check.py`（基于 d:/tmp/gvg_touchable_check.py）：
`python gvg_row_gear_check.py <xxx_fui.bytes> <ComponentName>` 输出控制器页表 + 每个子节点 vis/touch + gears（Disp/Disp2 带 pages，解析自 GObject.Setup_AfterAdd 子块 2，每条 nextPos(short)+gearIndex(byte)+controllerIndex(short)，GearDisplay/GearDisplay2 读 cnt(short)+ReadSArray）。
用途：确认运行时包是否已同步设计器改动、以及 gearDisplay/gearDisplay2 实际条件（层级导出与 XML 可能旧）。

### 检查占位条目类判断
凡是对 `my_force` 做条数判断（`#getMyForceList()`）的地方都不可信：服务端会返回固定 5 条含空占位。统一用 `GVG_DATA.getInst():isMyForceComplete()`。

### 公共完整性判断放 GVG_DATA
`isMyForceComplete()` 与 `getHoldForceCnt()` 都在 gvgDataMgr（前者面板共用，后者名额公式共用）；GVGPreparation/GVGHomePage 都调 `GVG_DATA.getInst():isMyForceComplete()`。

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s5/panel/gvg/{GVGPreparation,GVGCommissionPool,GVGHomePage,gvgDataMgr}.lua |
| 策划工程 XML | D:\y11\designer\branch\2026_09_24_gvg\FGUIProject\assets\GVGLeagueTeam\Component\{GVGCommissionControlPanel,GVGExchangeReceivedRow,GVGCommissionDepositPanel}.xml；GVGCommissionPool.xml |
| 运行时包 | Assets/StreamingAssets/guiTemplate/GVGLeagueTeam/GVGLeagueTeam_fui.bytes（r412966 12-16 15:46） |
| 数据配置 | autocode/Soldier.lua（4105=5阶虎豹骑 Lv=5）；s5/module/const.lua:793 UNLOCK_SP_LV=3 |
| 解析脚本 | D:\tmp\gvg_row_gear_check.py（新）、D:\tmp\gvg_touchable_check.py |
| 前序记忆 | session gvg_2026-12-02_commission_exchange_ui、project_gvg |
