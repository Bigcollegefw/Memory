---
project: champion_auction
date: 2026-07-23
seasons: 仅 s8
description: 预览期红点：策划妥协为"进游戏即亮红点"，c_req_cham_auc_open_status 设置 _previewRp，面板打开时消费
related_projects:
  - project_champion_auction
---

# 冠军拍卖 (s8) - 预览期红点

## 本次任务

冠军拍卖红点原本只在被反超时（`c_sync_cham_auc_red_point`）出现。需要改成预览期也会亮红点提醒玩家。

## 探索过程与最终方案

### 最初尝试：客户端本地状态管理

- **方案A**：在 `c_req_cham_auc_info_begin` 里用 `prevStage` 检测是否"刚进入"PREPARE 阶段，设 `_previewRp`
- **方案B**：在 `c_req_cham_auc_open_status(tag=true)` 时设 `_previewRp`，用 `_previewRpConsumed` 标记防止 reqData 回包重设
- **方案C**：服务端在 `c_sync_cham_auc_red_point` 里推 sentinel auId=0 表示预览期红点

### 核心困境

客户端无法跨会话判断"这个周期的预览红点是否已消费"。只有 `c_req_cham_auc_open_status(tag)` 一个布尔值，无法区分：

| 场景 | tag | 该不该亮 |
|------|-----|---------|
| 登录时活动刚开，预览期 | true | 该 ✅ |
| 登录时活动已开，竞拍期 | true | 不该 ❌ |
| 登录时活动已开，预览期但玩家看过 | true | 不该 ❌ |

### 最终方案：策划妥协

**进入游戏时只要拍卖活动开启，图标上就亮红点。** 不做跨会话消费追踪。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | `s8/panel/championAuction/championAuctionDataMgr.lua:118-127` | `c_req_cham_auc_open_status` 设/清 `_previewRp` |
| 新增 | `s8/panel/championAuction/championAuctionDataMgr.lua:324-332` | `checkHasPreviewRp()` + `consumePreviewRp()` |
| 修改 | `s8/panel/main/MainRightUp.lua:720-731` | `updateAuctionChampionRP` 加 `checkHasPreviewRp()` 判断 |
| 修改 | `s8/panel/championAuction/ChampionAuction.lua:145-148` | `__init__` 内 `consumePreviewRp()` 先于数据请求；**刻意跳过 `s_req_cham_auc_open_status`**，只用 `s_req_champion_auc_info` + `s_sync_cham_auc_red_point` |

## 关键决策

### 为什么 ChampionAuction:__init__ 不调 `getMgr():reqData()` 而改为内联两个协议

- **选了**：内联 `s_req_champion_auc_info()` + `s_sync_cham_auc_red_point()`，跳过了 `s_req_cham_auc_open_status()`
- **原因**：`reqData()` 包含 `s_req_cham_auc_open_status()`，服务端会回 `tag=true`（活动开启中），这会重新设置 `_previewRp = true`，导致 `consumePreviewRp()` 白调
- **没选**：`consumePreviewRp()` 放 `reqData()` 之后 —— 时序依赖异步回包，不可靠

### 为什么不用 `_previewRpConsumed` 跨 reqData 标记

- **原因**：策划妥协后不需要了。`_previewRp` 只在当前会话内有效，重新进游戏（重新 `reqData()`）会重新亮，这是策划接受的行为

## 完整调用链

```
进游戏 → reqData() → s_req_cham_auc_open_status()
  → c_req_cham_auc_open_status(true)
  → _previewRp = true
  → HOOK.doHook(OnChampionAuctionRedPointChanged)
  → MainRightUp.updateAuctionChampionRP
    → checkHasPreviewRp() → true
    → 按钮 comRedPoint 亮

玩家点按钮 → ChampionAuction:__init__
  → consumePreviewRp() → _previewRp=false, HOOK → 红点灭
  → s_req_champion_auc_info()    ← 不调 s_req_cham_auc_open_status！
  → s_sync_cham_auc_red_point()

活动关闭 → c_req_cham_auc_open_status(false)
  → _previewRp = false
```

## 注意事项

- `consumePreviewRp()` 只在当前会话有效。重新登录 → `reqData()` → `c_req_cham_auc_open_status(true)` → 红点再次亮起。**这是策划接受的行为。**
- 面板 init 跳过了 `s_req_cham_auc_open_status`。如果后续需要在面板内获取 open status 信息，要注意这个协议没有被调——不过 `isOpen` 已经在上一次 `reqData()` 时设好了。
- `updateAuctionChampionRP` 的红点判断是 `bChampionAuction or bPreviewAuction`（OR 逻辑），被反超红点和预览红点独立共存。
- `AuctionTips` 控制器只在 `bChampionAuction and stage==2`（竞拍期被反超）时显示 tips 文案，预览期不显示 tips。

## 关联文件

| 角色 | 路径 |
|------|------|
| DataMgr | `s8/panel/championAuction/championAuctionDataMgr.lua` |
| 主面板 | `s8/panel/championAuction/ChampionAuction.lua` |
| 主界面右上按钮 | `s8/panel/main/MainRightUp.lua` |
| 协议 | `for_caller.s_req_cham_auc_open_status`, `for_caller.s_req_champion_auc_info`, `for_caller.s_sync_cham_auc_red_point` |
| 数据表 | `autocode/ChampionAuction.lua` |
