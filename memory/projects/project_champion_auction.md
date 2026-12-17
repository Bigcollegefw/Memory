---
project: champion_auction
seasons: s1, s3, s5~s10, s1001 (s2/s4 赛季线已弃用，2026-11 核实)
description: 跨服拍卖(冠军拍卖)面板体系 — 数据表、协议、时间系统与时区机制
---

# 冠军拍卖 ChampionAuction (s8)

## 概述
冠军拍卖（即跨服拍卖）是联盟拍卖(UnionAuction)的跨服版本，UI 复用 `UnionAuction` FGUI 包。服务端协议参数比联盟拍卖少（无 `nextAucTime`、无 `goldCnt`、无自动竞价），所有时间计算需客户端自查 Const 表。

> ⚠️ **2026-11 更正**（推翻本文件早期记录）：
> 1. 早期记录"仅 s8 有"——实际 `panel/championAuction/` 目录 **s1~s10 + s1001 全存在**，dataMgr 同构；其中 **s2/s4 赛季线已弃用**（改动员确认），同步改动不含这两季
> 2. 协议已统一为 `c_req_cross_auc_info_begin` / `c_req_cross_auc_info`（早期记的 `c_req_cham_auc_info_begin` 为旧名）
> 3. 数据表已换为 `DATA_ACTIVITY_1114` = `autocode/ActReward/Act1114.lua`（早期记的 `autocode/ChampionAuction.lua` Const 同名函数仍在但 dataMgr 已不引用；拍品表 ChampionMultiple → ItemPutOn）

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
| 15 | 跨服拍卖每周开启时间 | s5 Act1114 实值: `{1}={5,12}, {2}={7,19}, {3}={7,20}, {4}={1,12}, {5}={1,24}` | 各阶段(weekday, hour)，**weekday 为 Lua wday 语义(1=周日)**，代码直接 `weekday - refDate.wday` 对齐；老 ChampionAuction 表是 1=周一 需 `(weekday%7)+1` 转换（s5 已注释掉） |

### Const[15] 阶段时间（s5 Act1114 实值，各赛季以配置现值为准）
| 阶段 | Const键 | 含义 | 对应 STAGE |
|------|---------|------|------------|
| 预览期 | {5, 12} | 周四 12:00 | PREPARE |
| 竞拍期 | {7, 19} | 周六 19:00 | AUCTION |
| 流拍期 | {7, 20} | 周六 20:00 | BUY |
| 公示期 | {1, 12} | 周日 12:00 | SHOW |
| 结束 | {1, 24} | 周日 24:00 | - |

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

## 时区机制（2026-11 补，已同步 s1/s3/s5~s10/s1001；s2/s4 弃用未同步）

**原理**: Const[15] 的 (weekday, hour) 是**服务器时区**钟点，而 Lua `os.date/os.time` 按设备本地时区解释——拼时间戳前必须 `hour + TIME_UTILS.getDiffTimeZone()`（本地−服务器；服务器时区由渠道定：东南亚 7/韩国 9/默认 8，见 `base/module/time/timeUtils.lua`）。

**改动点**: dataMgr `getTimeInWeek` 内、24点特判之后加一行 `hour = hour + TIME_UTILS.getDiffTimeZone()`（s5 在 L406）。hour 越界由 `os.time` 自动规范化兜底（联盟 `12+diff` 同款依赖）。倒计时 `txtCd`（stageLeftTime 相对秒）与阶段号（服务端下发）与时区无关，不要动。

**三层时区处理体系**（互补各管一层，细节见 session champion_auction_2026-11-02）:
1. 代码层: 联盟 `UnionAuctionNew` calculate*EndTime / 跨服 dataMgr `getTimeInWeek` 的 `hour+diff` 模式
2. 语言层 `[utc]` 标记（language.lua `utcReplace`）: 只加 `(UTC+7)` 式标签**不换数字**（国内包直接删除标记）
3. 语言层 `[t]19:00:00[/t]` 标记（`timeZoneRepl`）: **真换算数字**为设备本地钟点

联盟拍卖即"文案 [utc] + 面板本地换算"组合，跨服对齐此表现。文案里的钟点是写死数字，不跟 Const[15] 联动，改排期需策划手工同步文案。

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
- [champion_auction_2026-11-02_timezone_fix.md](.claude/memory/sessions/champion_auction_2026-11-02_timezone_fix.md) — 时区换算修复(s5 getTimeInWeek+getDiffTimeZone)+[utc]/[t] 文本标记机制全解+TIME_UTILS 函数表+3处记忆过时更正(全赛季/协议cross_auc/数据表Act1114)

> 联盟拍卖（同 FGUI 包的非跨服版）已单列 [project_union_auction.md](project_union_auction.md)，联盟侧 ComUnlist 双 tab 改版见其会话 union_auction_2026-11-13_comunlist_bought_tab.md（含跨服 user_get_auc_info=赠送遗留、Act1114ItemCheck 渲染参照）。
