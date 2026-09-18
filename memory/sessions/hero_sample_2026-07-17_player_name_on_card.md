---
project: hero_sample
date: 2026-07-17
seasons: s1~s1001 通用
description: 主公卡 Card_l/ComHeroBase 显示玩家名而非"主公"；WarMail 中正确显示对方玩家名
related_projects:
  - project_hero_sample
---

# 主公卡显示玩家名字 - Card_l/ComHeroBase + WarMail 透传

## 本次任务

主公卡（`DATA_HERO_BASE.isSampleHero(heroType)`）在各类 UI 中显示名字时，用 `DATA_CENTER.getUserName()`（玩家名）替代配置表 Name（"主公"），并在战报场景中展示对方玩家的主公卡名字。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | `s1/module/uifunclib.lua` L1279-1288 | `setHeroCardBase`：主公卡时用 `params.playerName`（默认当前玩家名）覆盖 `txt_HeroNameS2` |
| 修改 | `s1/module/warMailLibrary.lua` L1530-1567 | `setHeroCard`：`playerName` 从 `args` 透传到 `UI_FUNCLIB.setHeroCard` 的 params |
| 修改 | `s1/module/warMailLibrary.lua` L4308-4318 | `setHeroBuffInfo`：新增 `playerName` 参数，透传给 `WARMAIL_LIB.setHeroCard` |
| 修改 | `s1/panel/warMail/WarMailDetail.lua` L599 | `setListHero`：调用 `setHeroBuffInfo` 时传入 `forceInfo.userName` |

## 关键决策

### 1. `playerName` 放在 `params` 而非 `heroInfo`

- **选了**: `params.playerName`，通过 `setHeroCard(heroCard, heroInfo, params)` 的第三个参数传入
- **原因**: `params` 是 `setHeroCard` → `setHeroCardBase` 的自然通道；`heroInfo` 会被 `setHeroCardBase` 忽略
- **踩坑**: 最初 `warMailLibrary.setHeroCard` 把 `playerName` 放在了 heroInfo 表里（第二个参数），导致 `setHeroCardBase` 读不到

### 2. 在 `setHeroCardBase` 而非 `setHeroCard` 中判断

- **选了**: 在 `setHeroCardBase`（L1279）里加逻辑
- **原因**: 所有 `Card_l` 的 `txt_HeroNameS2` 设置都经过 `setHeroCardBase`，一处修改覆盖全部调用方
- **对比**: 放在 `setHeroCard` 需要额外处理直接调用 `setHeroCardBase` 的路径（如 `setNpcHeroCard`）

### 3. 默认值策略

- **选了**: `(params and params.playerName) or DATA_CENTER.getUserName()`
- **原因**: 不传 `playerName` 的调用方（HeroList、编队等）自动用当前玩家名，向后兼容

## 可复用模式

### 主公卡名字覆盖模式

```lua
-- setHeroCardBase 中
heroCard:getWidgetChild("txt_HeroNameS2"):setTextById(baseInfo.Name)
if DATA_HERO_BASE.isSampleHero(heroType) then
    local playerName = (params and params.playerName) or DATA_CENTER.getUserName()
    heroCard:getWidgetChild("txt_HeroNameS2"):setText(playerName)
end
```

### 战报 context 透传链

```
panels → warMailLibrary → UI_FUNCLIB.setHeroCard → setHeroCardBase
          ↑ 每个链路节点加 playerName 参数透传
```

## 注意事项

- **`setComHeroBaseInfo`（uifunclib.lua L422）和 HeroCamp 的 `updateBaseInfo`（HeroCamp.lua L399）未修改**：它们设置的是 `ComHeroBase` 组件的 `txtHeroName`，不是 `Card_l` 的 `txt_HeroNameS2`。如需同样效果，参照同一模式（`isSampleHero` + `getUserName`）
- **`playerName` 必须在 params 里**：`setHeroCardBase` 签名是 `(heroCard, baseInfo, heroType, params)`，第四个参数才是 params
- **WarMailMainNew 不直接走 `setHeroCardBase`**：它通过 `showContent`/`showSCntChange` 进入 warMailLibrary，那些函数内部又调了 `WARMAIL_LIB.setHeroCard`（已修改），间接受益
- **NPC 主将走 `setNpcHeroCard`**：NPC 的 heroType 不是主公卡，不受影响

## 关联文件

| 角色 | 路径 |
|------|------|
| 核心修改 | `s1/module/uifunclib.lua` — `setHeroCardBase` |
| 战报透传 | `s1/module/warMailLibrary.lua` — `setHeroCard` + `setHeroBuffInfo` |
| 战报入口 | `s1/panel/warMail/WarMailDetail.lua` — `setListHero` |
| 主公卡判断 | `autocode/Season/s1/HeroSample.lua` — `isSampleHero()` |
| 玩家名获取 | `DATA_CENTER.getUserName()` |
| 英雄列表 | `s1/panel/hero/HeroList.lua` — `setHeroCard` 调用方 |
