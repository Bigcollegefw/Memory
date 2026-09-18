---
project: champion_auction
date: 2026-08-03
seasons: 改动覆盖 s4~s9 全赛季(自动竞价移除 + 倒计时钳制，均已核实落地)；时间原理通用于 s7~s9
description: 冠军拍卖移除自动竞价(F-0005) + 公示期倒计时负数钳制 + 时间系统边界修正原理
related_projects:
  - project_champion_auction
  - project_union
---

# 冠军拍卖 — 自动竞价移除 / 倒计时负数 / 时间边界原理

## 本次任务
处理 AI 审查 F-0005（冠军拍卖自动竞价模式 UI/模块名/协议参数错误），重读代码后确认冠军不需要自动竞价，**移除自动竞价代码**（而非修复它的 bug）；连带处理公示期倒计时变负数、梳理时间系统边界修正原理。

## 改动文件（均已核实落地）

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 移除功能 | `s4~s9/panel/championAuction/ChampionAuctionOper.lua` | 删 `updateAutoBidding`/`btnAddAuto`/`btnReduceAuto`/`btnAutoBidding`/`btnCancel`/`btnBuy`自动分支；`priceType` 锁0、`IsAuto` 锁0；清理死变量。6 赛季全清（grep `btnAutoBidding\|updateAutoBidding` 零残留） |
| 改 | `s4~s9/panel/championAuction/ChampionAuction.lua` | `itemRendererTime` 倒计时钳制负数（6 赛季 L715/716 全落地） |

## 关键决策

### F-0005：移除自动竞价，而非修复
- **选了**: 把自动竞价整条链路从 Lua 移除（手动出价链路本就独立完整，不受影响）
- **原因**: 冠军拍卖需求上不要自动竞价。四条缺陷全在自动竞价链路里，移除代码即消除审查，比逐个修 bug 更干净，且不留半残功能
- **没选**: 点改修 bug 保留功能（`getControllerIndex`→`setControllerIndex`、`CHAMPION_AUCTION`→`PANEL_CHAMPION_AUCTION`、标量包数组、删联盟协议）——保留了要弃用的功能，维护负担和误入风险都在
- **四条缺陷性质**（都是联盟代码复制时带过来的错误）：
  1. `getControllerIndex("priceType",1)` 应为 `setControllerIndex`（getControllerIndex 是读取，传 value 无效）
  2. `CHAMPION_AUCTION.transItemInfo` 模块不存在（手动路径用的是 `PANEL_CHAMPION_AUCTION.transItemInfo`）
  3. 自动提交 `s_add_champion_auc_price(auId, price)` 传两个标量，PTO 要 `cham_auc_item_price[]` 数组（手动路径 `{{auId=,price=}}` 才对）
  4. `s_cancel_auto_add_auc_price` 是联盟协议，冠军**没有**对应取消协议（grep 全仓只在 `union/` 下）

### ConAuction 组件：controller 隐藏机制（移除功能不用改 FGUI 的关键）
查 [UnionAuction.md ConAuction](../../.claude/fgui_hierarchy/UnionAuction.md) 组件，控制器 `priceType`[手动出价,自动出价,买断] `IsAuto`[否,是]。**所有自动竞价 UI 都靠这两个 controller 的 gear 控制显隐**：
- `btnCancel` → `gear=Disp:IsAuto[是]`
- `btnAddAuto`/`btnReduceAuto`/`groupAddPriceAuto`/`n63` → `gear=Disp:priceType[自动出价]`

所以 Lua 把 `priceType` 永远停手动出价(0)、`IsAuto` 停否(0)，自动 UI **自动隐藏**，不用改 FGUI 资源。
- **例外**: `btnBidding`/`btnAutoBidding` 两个 tab 按钮 `gear=Disp:priceType[手动出价,自动出价]`——手动状态下仍显示。要彻底隐藏需改 FGUI gear，Lua 改不了。当前处理：不绑回调，点击无反应（不崩）。

### 移除后手动出价链路（完整，未受影响）
```
InitFunc → initPanel(priceType锁0) → updatePanel
  basePrice = getMultiplePriceByItemId × itemCnt（星石有技能 ×Const[6]）
  myPrice = info.price + basePrice × _auctionCnt × Const[7]=0.1
  btnBuy: myPrice>余额→充值确认; 否则 s_add_champion_auc_price({{auId,price}}) + 确认面板 + close
```
`myPrice` 是 `updatePanel` 的 local，靠每次 updatePanel 重新 `setTouchUpFunc` 绑定闭包捕获最新值（加减价后用的是最新价）。

### 更正 08-11 session 的"自动竞价=误报"
[08-11 batch session](champion_auction_2026-08-11_batch_auction_bugfix.md) 把 F-0005 记为「误报，Oper/Buy 强制 IsAuto=0」——那是**中间态**。本次已把自动竞价代码**彻底移除**（不只是锁 IsAuto=0），最终形态是 Oper 只剩手动出价。project 差异表「自动竞价：冠军=无」描述的是这个最终状态。

## 可复用模式

### 公示期倒计时负数根因与钳制
- **根因**: `itemRendererTime` 的 `stage==idx` 分支无条件 `setText(getStageRTLeftTime())`。公示期(SHOW)是最后阶段，结束后服务端不推新阶段，`_stage` 永远停在 SHOW，`stage==idx` 恒成立；定时器 `leftTime<=0` 分支每秒 `listTime:setItemsNum(4)` 重渲染，把负数写进 txtCd。
- **钳制**: `getStageRTLeftTime()` 是通用语义函数（`updateRefreshTimer`/阶段判断都用），**不能改它的返回值**。只在显示点钳制：
  ```lua
  local leftTime = dataMgr:getStageRTLeftTime()
  txtTime:setText(FUNCLIB.ConvertSecondToDHMS2(leftTime < 0 and 0 or leftTime))
  ```
- **通用原则**: 倒计时归零后应停在 00:00:00 的，在显示层钳制 `x < 0 and 0 or x`，不动底层取值函数。

### 时间系统 +7/-7 天边界修正原理（补充 project 时间函数表）
`getTimeInWeek(weekday, hour, refTime)` 的语义是「算 refTime 所在日历周内的某个 weekday 时间戳」，**不做跨周判断**。跨周纠正交给调用方，两个调用方方向相反：

| 调用方 | refTime | 修正 | 触发条件 |
|--------|---------|------|----------|
| `getEndTime`（总结束锚点 {1,24}周日24:00） | 当前阶段结束时间 | `if endTime < stageEndTime then +7天` | 当前还在周日之前（周四/五/六），算出的周日是上周，+7 跳本周 |
| `getStageStartTime`（各阶段开始） | endTime（周日24:00） | `if startTime > endTime then -7天` | 算出的阶段落到下周，-7 拉回本周 |

- 当目标 weekday 编号 < 当前 weekday 编号时，`diff = weekday - wday` 为负，`getTimeInWeek` 给的是上周日期，靠调用方 +7 修正。这是正常路径，不是 bug。
- **配表 weekday 直接是 Lua wday**（1=周日..7=周六），`getTimeInWeek` 里 `diff = weekday - refDate.wday` 直接相减，**不需要 `(weekday%7)+1` 转换层**（早期配表值非标准 wday 时用过转换，配表改为标准 wday 后转换层已去除）。

## 注意事项
- **冠军拍卖无自动竞价**: 任何在 Oper/Buy 看到 autoAddPrice/IsAuto/btnAutoBidding 残留，都是联盟代码复制物。核实「冠军 vs 联盟差异表」+ 策划需求，别照联盟修。
- **倒计时显示层钳制优先于改取值函数**: `getStageRTLeftTime` 多处依赖，改返回值会波及 `updateRefreshTimer`/阶段判断。
- **DataMgr 时间函数已从主面板收归**（见 08-11 session），主面板 `getStageStartTime` 等是薄包装 `return getMgr():getXxx()`。倒计时负数钳制在主面板 `itemRendererTime` 显示层做。

## 关联文件

| 角色 | 路径 |
|------|------|
| 出价弹窗(移除自动竞价) | `s4~s9/panel/championAuction/ChampionAuctionOper.lua` |
| 主面板(倒计时钳制) | `s4~s9/panel/championAuction/ChampionAuction.lua` |
| DataMgr(时间函数收归处) | `s9/panel/championAuction/championAuctionDataMgr.lua` |
| ConAuction 组件层级 | `.claude/fgui_hierarchy/UnionAuction.md` |
| 联盟出价弹窗(对照) | `s9/panel/union/UnionAuctionOper.lua` |
| 协议 | `for_caller.s_add_champion_auc_price`(数组)、联盟 `s_cancel_auto_add_auc_price`(冠军无) |
