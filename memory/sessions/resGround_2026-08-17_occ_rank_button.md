---
project: resGround
date: 2026-08-17
seasons: 仅 s8（机制跨赛季通用）
description: 资源地/内城资源地新增"攻占排行榜"OrderMenu 按钮，跳转 RANK 首占榜并定位当前土地等级页签
related_projects:
  - project_resGround
  - project_rank
---

# 资源地 (仅 s8) - 攻占排行榜跳转按钮 + Rank 等级页签定位

## 本次任务
点击外城资源地和内城资源地弹出的 OrderMenu 新增"攻占排行榜"按钮，点击跳转排行榜 RANK 面板的"资源地首占榜"页签（STATE.USER_OCC），并定位到当前土地等级的页签。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `base/module/const.lua:335-336` | 新增 `ORDER_MENU_OCC_RANK = 301`（外城 Outside 表）、`ORDER_INNER_MENU_OCC_RANK = 74`（内城 Inside 表），策划已配表 |
| 改 | `s8/panel/Rank/Rank.lua` InitFunc | 签名改 `InitFunc(state, occLev)`；`_rglevReady=false`、`_initOccLev=occLev`（无条件赋值防面板复用残留）、`setOccLev(occLev or 1)` |
| 改 | `s8/panel/Rank/Rank.lua` rglev 回包 | `_rglevReady=true`；occLev > maxLev+1 时 clamp 到 maxLev，`bClamped` 时补请求 `switchShowType()` |
| 改 | `s8/panel/Rank/Rank.lua` rgrank 回包 | else 分支加界检查 `elseif lev <= self._occMaxLev + 1`，超界回声丢弃防乒乓 |
| 改 | `s8/panel/Rank/Rank.lua` 首占tab回调 | `setOccLev(self._occMaxLev)` 包进 `if self._rglevReady then`（模拟点击时回包未到则跳过） |
| 改 | `s8/module/scene/entity/resGround.lua:1293-1298` | getBtnConfTbl 尾部 cbFunc 前统一插入（己方/敌方/无主三态全覆盖），门槛 `resGroundLevel >= 6` |
| 改 | `s8/module/innerScene/entity/innerResGround.lua:526-530` | btnConfTbl 组装末尾插入（内城 sortBtn=false 按插入顺序显示在最后），门槛 `level >= 6` |
| 改 | `s8/module/sceneUI/menu.lua:1352` | BTN_SORT_RANK 表末尾加 `CONST.ORDER_MENU_OCC_RANK`（外城菜单默认排序） |

## 关键决策

### clamp 目标用 maxLev 而非 maxLev+1
- **选了**: 传入等级超出 `maxLev+1` 时压到 `maxLev`
- **原因**: 与原版"手点首占 tab 定位最高首占等级"的定位逻辑一致；`maxLev+1` 本身是合法页签（下一个没人首占的等级）不 clamp
- **没选**: 压到 maxLev+1（语义跳档：点 10 级地 maxLev=13 时应给 13 不是 14）

### 按钮显示门槛 level >= 6
- **选了**: 内外城都加 `>= 6` 门槛（硬编码）
- **原因**: 首占榜页签从 `OCC_MIN_DISPLAY_LV = 6` 开始显示（Rank.lua local），低等级地块跳过去只会被下限保护顶到 6 级页签，等级对不上不如不显示；内城 level=0（未开垦）天然被排除
- **注意**: 硬编码 6 与 Rank.lua 的 local 常量脱钩，若策划改页签起始等级需同步三处

### 军屯不做特殊处理（用户确认）
军屯 = 己方资源地 + hasJobEff，与普通资源地走同一个 `getBtnConfTbl`，排行榜按钮显示是需求内行为（当初需求"己方/敌方/未占领三种都显示"），无需排除。

### `_rglevReady` 标志位
- **选了**: 专用布尔标志记录 rglev 回包是否到达
- **没选**: 用 `_occMaxLev > 1` 判断"回包是否已到"——**失败过**：`setOccLev()` 有副作用会把 `_occMaxLev` 顶到 `OCC_MIN_DISPLAY_LV`(6)，InitFunc 里调 `setOccLev(occLev)` 后条件就失效了

## 踩坑记录（时序排查全过程）

### 坑1: 首占 tab 回调覆盖外部传入等级
InitFunc 末尾 `btn:callTouchUpFunc()` 模拟点击首占 tab，触发的 tab 回调第一行是 `setOccLev(self._occMaxLev)`（原版"手点 tab 定位最高等级"逻辑）。模拟点击发生在 rglev 回包**之前**，`_occMaxLev` 还是初始值 1（后被副作用顶成 6），把外部传入的 occLev 覆盖成 6。修复：包进 `if self._rglevReady then`。

### 坑2: setOccLev 的副作用
```lua
function clsPanel:setOccLev(lev)
    self._occLev = math.max(tonumber(lev), OCC_MIN_DISPLAY_LV)
    self._occMaxLev = math.max(OCC_MIN_DISPLAY_LV, self._occMaxLev)  -- 副作用！
end
```
任何调用都会把 `_occMaxLev` 抬到至少 6，导致"用 _occMaxLev 判断回包是否到达"的方案失效。教训：**判断异步回包是否到达，不能用会被其他代码顺手修改的变量，要用专用标志位**。

### 坑3: rgrank 回包 else 分支的乱序同步机制会打架
else 分支设计意图是"乱序回包时客户端同步到服务端状态并重发"，但它假设回包 lev 永远合法。clamp 场景下出现"客户端已放弃但请求还在飞"的超界 lev 回声，每次回声都把 `_occLev` 拉回超界值 → 无限乒乓请求。修复：else 加界检查 `lev <= _occMaxLev + 1`，超界回声直接丢弃。
> **后续 (2026-08-19)**: 界检查 `+1` 版仍乒乓——`_occMaxLev` 被 OCC_MIN_DISPLAY_LV 顶到 6，6+1=7 恰好放行用户点的 7；且界检查只挡数值超界，挡不住两个合法 lev 互打。最终删除整个 elseif 分支（过期回声直接丢弃）根治，见 [rank_2026-08-19_rgrank_elseif_pingpong.md](rank_2026-08-19_rgrank_elseif_pingpong.md)。

### 排查方法论
异步时序 bug 打日志**必须打值不只打标记**（`print("2222")` 无效，`print(lev, self._occLev, maxOccLev)` 才能定位）；打印位置要覆盖"请求发出处"和"回包到达处"两端。

## 可复用模式

### OrderMenu 新增按钮全流程（外城）
1. 策划在 OrderMenu 表加行（Outside sheet）→ autocode 导出 id/BtnIcon/BtnLabel
2. `base/module/const.lua` 加常量 `ORDER_MENU_XXX = id`
3. 实体脚本 `getBtnConfTbl` 里 `SCENE_UTILS.genBtnConf(CONST.ORDER_MENU_XXX, func)` + `table.insert`
4. `module/sceneUI/menu.lua` 的 `BTN_SORT_RANK` 表加 id 定排序（不加 = 排序值 0 排最前）
5. 图标路径: `assets/res/ui/scenebtnicon/<BtnIcon>`，打包生成 .png.b + fileInfo.lua hash

### 内城差异
- 用 `genInnerBtnConf`（读 Inside 表，id 独立）
- 内城菜单 `sortBtn = false` 不排序，按 btnConfTbl 插入顺序显示，**不需要**动 BTN_SORT_RANK

### 外部跳转 Rank 并定位页签
```lua
-- 调用方（实体脚本顶部定义 local，STATE 是 Rank.lua 的 local 拿不到）
local RANK_STATE_USER_OCC = 99999
PANEL.create(nil, "RANK", RANK_STATE_USER_OCC, level)  -- level = 目标页签等级
```
先例：EleganceMainUI.lua 的 `local RANK_STATE_USER_FENGHUA = 16` 同款做法。

## 关联文件
| 角色 | 路径 |
|------|------|
| 按钮配置表(autogen) | `autocode/OrderMenu.lua`（Outside=外城 / Inside=内城） |
| 排行榜面板 | `s8/panel/Rank/Rank.lua` |
| 外城实体 | `s8/module/scene/entity/resGround.lua` |
| 内城实体 | `s8/module/innerScene/entity/innerResGround.lua` |
| 菜单排序 | `s8/module/sceneUI/menu.lua` |
| 首占协议 | `s_req_firocc_rglev`(查全服最高首占) / `s_req_firocc_rgrank(lev)`(查某等级首占榜) |
