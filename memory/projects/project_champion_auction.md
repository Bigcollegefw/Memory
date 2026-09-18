---
project: champion_auction
seasons: s8 (仅 s8 有，联盟拍卖的跨服版本)
description: 冠军拍卖(跨服拍卖)面板体系 — 数据表、面板、DataMgr、协议
---

# 冠军拍卖 ChampionAuction (s8)

## 概述
冠军拍卖是联盟拍卖(UnionAuction)的跨服版本，UI 复用 `UnionAuction` FGUI 包。服务端协议参数比联盟拍卖少（无 `nextAucTime`、无 `goldCnt`、无自动竞价），所有时间计算需客户端自查 Const 表。

## 核心文件

| 文件 | 角色 |
|------|------|
| `autocode/ChampionAuction.lua` | 数据表: `ChampionMultiple`(拍品配置)、`Const`(阶段时间/价格系数等) |
| `s8/panel/championAuction/ChampionAuction.lua` | 主面板: 拍品列表、时间显示、tab切换 |
| `s8/panel/championAuction/ChampionAuctionOper.lua` | 出价弹窗: 手动/自动出价 |
| `s8/panel/championAuction/ChampionAuctionBuy.lua` | 买断确认 |
| `s8/panel/championAuction/ChampionAuctionBuyConfirm.lua` | 买断成功弹窗 |
| `s8/panel/championAuction/ChampionBatchAuction.lua` | 批量竞价 |
| `s8/panel/championAuction/championAuctionDataMgr.lua` | 数据管理器 |

## 数据表结构

### ChampionMultiple
```lua
[101] = {
    ItemId = 18005,        -- 道具ID
    Price = 500,           -- 初始价格
    Level = 3,             -- 品质等级
    AuctionItemNum = 1,    -- 拍卖数量
    DatePutOn = {1, 2},    -- 上架轮次
    Round = 0,             -- 轮次
    PutOnNum = 2,          -- 上架数量
    GrowthFactor = 1.0,    -- 增长系数
    Attr = {...},          -- 属性范围
    Skill = {...},         -- 技能范围
}
```

### Const 表（跨服拍卖专用）
| ID | Name | 值 | 用途 |
|----|------|----|------|
| 5 | 不同道具初始竞拍价格 | Value3: `{18001=20, 18004=100, 18005=250}` | 旧价格表(已废弃，改用ChampionMultiple.Price) |
| 6 | 星石有技能时价格翻倍 | Value1=2 | ⚠️ 冠军拍卖星石【不翻倍】(策划需求)，Batch/Buy/Oper 翻倍代码全注释，Const[6] 实际未用 |
| 7 | 竞拍每次需要加价的百分比 | Value2=0.1 | `basePrice * count * 0.1` |
| 8 | 开启持续时间 | Value1=3600 | 竞拍阶段1小时 |
| 12 | 自动竞价最小加价次数 | Value1=3 | |
| 15 | 跨服拍卖每周开启时间 | Value3: `{1}={4,12}, {2}={5,19}, {3}={5,20}, {4}={6,12}, {5}={7,24}` | 各阶段(weekday, hour) |

### Const[15] 阶段时间
| 阶段 | Const键 | 含义 | 对应 STAGE |
|------|---------|------|------------|
| 预告期 | {4, 12} | 周四 12:00 | PREPARE |
| 竞拍期 | {5, 19} | 周五 19:00 | AUCTION |
| 流拍期 | {5, 20} | 周五 20:00 | BUY |
| 公示期 | {6, 12} | 周六 12:00 | SHOW |
| 结束 | {7, 24} | 周日 24:00 | - |

## DataMgr 协议入口

`c_req_cham_auc_info_begin(self, curStage, stageLeftTime)` — 只有2个参数（对比联盟有4个）。

- `curStage`: 服务端阶段号，经 `LOC_STAGE_2_SRV_STAGE` 映射到本地 STAGE
- `stageLeftTime`: **当前阶段剩余秒数**，非时间戳，非总剩余

## 关键函数表

### autocode/ChampionAuction.lua
| 函数 | 作用 |
|------|------|
| `getMultiplePriceByItemId(itemType)` | 遍历 ChampionMultiple 返回匹配 ItemId 的 Price |
| `getStatusTimeTbl()` | 返回 Const[15] 阶段时间配置 |
| `getAuctionDuration()` | 返回 Const[8] = 3600 |
| `getAddPriceRate()` | 返回 Const[7] = 0.1 |
| `getPriceRatio()` | 返回 Const[6] = 2 |

### 主面板时间函数
| 函数 | 作用 |
|------|------|
| `getTimeInWeek(weekday, hour, refTime)` | 计算 refTime 所在周的目标(weekday, hour)的时间戳 |
| `getAuctionEndTime()` | 返回当前周期的总结束时间（周日24:00） |
| `getStageStartTime(targetStage)` | 返回指定阶段的开始时间戳 |

## 与联盟拍卖的差异

| 维度 | 联盟拍卖 | 冠军拍卖 |
|------|----------|----------|
| 数据表 | `UnionAuction.lua` | `ChampionAuction.lua` |
| DataMgr | `unionAuctionDataMgr.lua` | `championAuctionDataMgr.lua` |
| 协议参数 | curStage, stageLeftTime, goldCnt, nextAucTime | curStage, stageLeftTime |
| 自动竞价 | 有 (autoAddPrice) | 无 |
| 红点协议 | `c_sync_auction_red_point` | `c_sync_cham_auc_red_point` |
| Hook前缀 | `OnUnion*` | `OnChampion*` |
| 价格来源 | `getConstValue(5)` | `ChampionMultiple.Price` |
| 拍卖期次标识 | `getNextAucTime()` (本期固定时间戳) | ⚠️ `getRecvTime()` 是动态当前时间(错用)，已改 `getCurAuctionStartTime()` (本期固定) |
| PAGE枚举 | AUCTION=1, BUY=2 | PREPARE/SHOW 是死代码(全局零引用)，实际只用 AUCTION/BUY，应改回 {AUCTION=1,BUY=2} |
| comBox tab数 | 3 | 3 (n75 三分类: 全部/竞拍/流拍) |
| 星石技能翻倍 | 启用 (`*getConstValue(6)`) | ⚠️ 不翻倍(策划需求)，Const[6] 未用 |

## 批量竞价架构与坑（ChampionBatchAuction）

数据结构（关键，易混）：
- `_needAuctionItemList`：DataMgr 内部表引用（竞拍期 `getNeedAuctionItemList` 直接 return，**非副本**）→ 别名赋值再写 nil 会污染 DataMgr
- `_listUnionDress/_listPersonalDress/_listGem`：按 kind 分流的三页签数组（58神兽装扮 / 57+16战报皮肤+名称特效 / 30星石）
- `_itemList`：当前页签数组（updatePanel 按 tab 选），**不含勾选状态**
- `_chooseItemData`：`auId→info` 字典，勾选状态，**全局跨页签**不随 tab 变
- 空校验/提交/总价 = 「当前页 `_itemList` ∩ 已勾选 `_chooseItemData`」，必须交叉查 auId，单独看哪个都不对

计价（星石不翻倍，策划需求）：`basePrice=getMultiplePriceByItemId`（非星石 `*itemCnt`），`提交价=info.price + basePrice*count*getAddPriceRate(0.1)`。Batch/Buy/Oper 翻倍代码全注释。

存档 key 设计坑：
- `SAVE_DATA.saveKey(fileName,key,value)`：fileName 当文件、key 当文件内子键（见 `base/module/data/saveData.lua`）
- 期次标识**必须本期固定**。⚠️ 冠军曾用 `getRecvTime()`（=`SERVER_TIME` 当前秒，每次打开主面板都变）→ key 每次变 → 存档永远读不回 → 每次走 else 别名分支（让别名污染高频触发，非偶发）。已改 `getCurAuctionStartTime()`（本期竞拍开始时间戳，固定）
- 联盟用 `getNextAucTime()`（固定）无此问题。冠军/联盟存档必须隔离 fileName+前缀

DataMgr 时间方法（已从主面板收归，主面板改薄包装）：`getEndTime()`（本期周日24:00）/`getStageStartTime(stage)`/`getCurAuctionStartTime()`（=getStageStartTime(AUCTION)），依赖 `getStatusTimeTbl(Const[15])+getStageRTLeftTime+SERVER_TIME`

AI 审查易误报点（先查需求+联盟差异表，别只看联盟写法）：自动竞价（冠军无）、星石翻倍（不翻倍）、跨页提交（按当前页提交是需求）

## 相关会话

- [champion_auction_2026-07-21_init_fixes.md](.claude/memory/sessions/champion_auction_2026-07-21_init_fixes.md) — 初始适配：价格/时间系统/红点/自动竞价/批量竞价5项修复
- [champion_auction_2026-07-23_preview_redpoint.md](.claude/memory/sessions/champion_auction_2026-07-23_preview_redpoint.md) — 预览期红点：策划妥协"进游戏即亮"，_previewRp + consumePreviewRp 模式
- [champion_auction_2026-08-11_batch_auction_bugfix.md](.claude/memory/sessions/champion_auction_2026-08-11_batch_auction_bugfix.md) — 批量竞价多bug修复(别名污染/存档key失效/星石计价/n75 PAGE偏移)+AI审查三结论澄清+联盟批量同源祖传bug
- [champion_auction_2026-08-03_autobid_remove_timer.md](.claude/memory/sessions/champion_auction_2026-08-03_autobid_remove_timer.md) — F-0005自动竞价代码彻底移除(非锁IsAuto;更正08-11中间态)+ConAuction controller隐藏机制+公示期倒计时负数钳制+时间+7/-7边界原理
