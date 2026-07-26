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
| 6 | 星石有技能时价格翻倍 | Value1=2 | 技能星石 `basePrice * 2` |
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
| 拍卖期次标识 | `getNextAucTime()` (时间戳) | `getRecvTime()` (替代) |
| PAGE枚举 | AUCTION=1, BUY=2 | PREPARE=1, AUCTION=2, BUY=3, SHOW=4 |
| comBox tab数 | 3 | 3 (可能需改为4) |

## 相关会话

- [champion_auction_2026-07-21_init_fixes.md](.claude/memory/sessions/champion_auction_2026-07-21_init_fixes.md) — 初始适配：价格/时间系统/红点/自动竞价/批量竞价5项修复
- [champion_auction_2026-07-23_preview_redpoint.md](.claude/memory/sessions/champion_auction_2026-07-23_preview_redpoint.md) — 预览期红点：策划妥协"进游戏即亮"，_previewRp + consumePreviewRp 模式
