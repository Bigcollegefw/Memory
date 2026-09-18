---
project: champion_auction
date: 2026-07-21
seasons: s8
description: 冠军拍卖(ChampionAuction)面板初始化：价格改用ChampionMultiple、时间系统重写、红点钩子修正、去除自动竞价
related_projects: []
---

# 冠军拍卖 ChampionAuction (s8) - 初始适配修复

## 本次任务
冠军拍卖面板是联盟拍卖的跨服版本，从联盟拍卖代码复制后需要适配。本轮修复了 5 个核心问题：价格数据源切换、时间显示系统重写、红点消除链路修复、去除自动竞价残留、批量竞价存储键修正。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 新增函数 | `autocode/ChampionAuction.lua` | 新增 `getMultiplePriceByItemId()` 从 ChampionMultiple 表按 ItemId 查 Price |
| 修改 | `s8/panel/championAuction/ChampionAuctionOper.lua` | 第22行+第190行: `getConstValue(5)[info.itemType]` → `getMultiplePriceByItemId(info.itemType)` |
| 修改 | `s8/panel/championAuction/ChampionAuction.lua` | 新增 `getTimeInWeek()` 辅助函数；重写 `getAuctionEndTime()`、`getStageStartTime()`；删除 `getCurrentAuctionStartTime()`、`calculateBuyStageEndTime()`、`calculateShowStageEndTime()`；修正红点钩子名；简化 AUCTION 阶段 priceType 逻辑；修改 PAGE 枚举 |
| 修改 | `s8/panel/championAuction/ChampionBatchAuction.lua` | 第42行+第65行: `getNextAucTime()` → `getRecvTime()` |

## 关键决策

### 1. 价格数据源: Const[5] → ChampionMultiple.Price
- **选了**: 新增 `getMultiplePriceByItemId(itemType)` 遍历 `ChampionMultiple` 表，返回匹配 ItemId 的第一条 Price
- **原因**: Const[5] 是老的 itemType→固定价格映射 `{18001=20, 18004=100, 18005=250}`，ChampionMultiple 的 Price 是策划配表的实际价格（如 18005=500）
- **注意**: 多条目同 ItemId 时 Price 一致（101/102/103 都是 ItemId=18005, Price=500），取第一个即可

### 2. 时间系统: 从联盟的 "nextAucTime锚点法" 改为 "stageLeftTime + Const[15]反推法"
- **选了**: 用 `stageLeftTime`（当前阶段剩余秒数）+ Const[15]阶段时间表 自算所有阶段时间
- **原因**: 冠军拍卖协议 `c_req_cham_auc_info_begin` 只传 `curStage` + `stageLeftTime`，没有 `nextAucTime`（联盟拍卖才有）
- **算法**:
  1. `stageEndTime = now + getStageRTLeftTime()` → 当前阶段结束时间戳
  2. `getTimeInWeek({7,24}, stageEndTime)` → 当前周期的"周日24:00"（总结束锚点）
  3. 如果锚点 < 阶段结束时间 → 跳到下周（+7天）
  4. 各阶段开始时间 = `getTimeInWeek(Const[15][stage], endTime)` → 如果算到 endTime 之后 → 回退一周
- **没选**: 从总结束时间戳硬算各阶段时长再相减（因为 Const[15] 不存时长，各阶段时长是隐含的=下一阶段开始-当前阶段开始）

### 3. 红点钩子: OnUnion → OnChampion
- **改了**: `OnUnionAuctionRedPointChanged` → `OnChampionAuctionRedPointChanged`
- **原因**: champion dataMgr 的 `c_sync_cham_auc_red_point` 事件触发的是 `OnChampionAuctionRedPointChanged`，panel 监听错钩子导致红点永不刷新
- **红点链路**: `consumeAuctionRp(auId)` → `for_caller.s_read_cham_auc_red_point()` → 服务端回推 `c_sync_cham_auc_red_point(auIdList)` → dataMgr 重建 `_rpTbl` → `HOOK.doHook(OnChampionAuctionRedPointChanged)` → panel 的 `updateRp()` → `refreshVirtualList()` → item renderer 重判红点

### 4. 去除自动竞价: priceType 简化
- **改了**: AUCTION 阶段（第193行）删除 `autoAddPrice` 三元判断 → `info.selfPrice >= info.price and isMyPrice and 1 or 2`
- **原因**: 冠军拍卖不设自动竞价，服务端不返回 `autoAddPrice` 字段
- **priceType**: 0=未出价, 1=我领先, 2=我被反超（无3=自动竞价）
- **BUY 阶段**（第207行）原本就没有 autoAddPrice 引用，无需改
- **IsAuto** 已硬编码为 0，无需改

### 5. ChampionBatchAuction 存储键: getNextAucTime → getRecvTime
- **改了**: `string.format("auction_batch_item_list%s%s", getRecvTime(), getUserId())`
- **原因**: `CHAMPION_AUCTION_DATA_MGR` 没有 `getNextAucTime()`（联盟有），`getRecvTime()` 在每次拉取拍卖数据时更新，同样能区分不同拍卖期
- **语义**: id 用作 `SAVE_DATA` 键持久化勾选列表 → 同一拍卖期内恢复勾选 → 下一期 recvTime 变化自动重置

## 可复用模式

### stageLeftTime → 绝对时间戳的转换模式
```lua
-- Const weekday: 1=周一..7=周日 → Lua wday: 1=周日..7=周六
local function getTimeInWeek(weekday, hour, refTime)
    local targetWday = (weekday % 7) + 1
    local refDate = os.date("*t", refTime)
    local diff = targetWday - refDate.wday
    local day = refDate.day + diff
    if hour == 24 then day = day + 1; hour = 0 end
    return os.time({year = refDate.year, month = refDate.month, day = day, hour = hour, min = 0, sec = 0})
end
-- 调用方负责判断是否需要 ±7天
```

### 红点消除链路三要素
1. panel 监听正确的 `HookType`（必须匹配 dataMgr 触发的钩子名）
2. `consumeAuctionRp` 发协议给服务端
3. 服务端回推 `c_sync_*_red_point` → dataMgr 重建 `_rpTbl` → 触发钩子 → panel 刷新列表

## 注意事项
- 冠军拍卖协议参数（2个）比联盟拍卖（4个）少，缺少 `nextAucTime` 和 `goldCnt`
- ChampionAuction.lua 的 PAGE 枚举改了但 `comBox` tab 项数（3个）未对应调整，可能需要单独处理
- `getMultiplePriceByItemId` 找到第一个匹配 ItemId 即返回，如果后续需要按 Level/Round 精确匹配需要扩展参数
- ChampionBatchAuction.lua 第42行第65行已经改为 `getRecvTime()`，但联盟版用的是绝对时间戳（不同期键不同），冠军版 recvTime 在 reqData 时更新，如果同一期内多次 reqData 会导致键变化

## 关联文件

| 角色 | 路径 |
|------|------|
| 数据表 | `autocode/ChampionAuction.lua` |
| 面板主界面 | `s8/panel/championAuction/ChampionAuction.lua` |
| 出价弹窗 | `s8/panel/championAuction/ChampionAuctionOper.lua` |
| 批量竞价 | `s8/panel/championAuction/ChampionBatchAuction.lua` |
| 数据管理器 | `s8/panel/championAuction/championAuctionDataMgr.lua` |
| 联盟版对比参考 | `s8/panel/union/UnionAuctionNew.lua` |
| 联盟数据管理器 | `s8/panel/union/unionAuctionDataMgr.lua` |
| 协议 | `for_caller.s_req_champion_auc_info`, `for_caller.s_read_cham_auc_red_point`, `for_caller.s_add_champion_auc_price` |

## 后续工作
- [ ] PAGE 枚举增加了 PREPARE 但 comBox 仍只有 3 个 tab，需确认是否需要第四 tab
- [ ] ChampionBatchAuction 的 `getRecvTime()` 在同一期内多次 reqData 会导致存储键变化，需确认是否接受还是改用其他稳定标识
- [ ] `ChampionAuctionOper.lua` 第22行 `updateAutoBidding` 逻辑本身在冠军拍卖中是否需要保留（如果彻底无自动竞价可整个删除该函数）
- [ ] 补测试: 阶段切换时 `getTimeInWeek` 是否能正确计算（特别是跨周边界场景）
