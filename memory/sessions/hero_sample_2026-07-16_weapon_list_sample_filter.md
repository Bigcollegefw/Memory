---
project: hero_sample
date: 2026-07-16
seasons: s1（逻辑 s1~s1001 通用，仅改了 s1）
description: SpWeaponUnlockList 专武列表屏蔽未拥有主公卡武器，bDefault 数据源原理解析
related_projects:
  - project_hero_sample
---

# 拜师系统 (s1) - 专武列表主公卡屏蔽

## 本次任务

在 `SpWeaponUnlockList`（专武列表弹窗）中屏蔽主公卡的武器：未拜师时全部不显示，拜师后只显示已拜师的那一个主公。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | `s1/panel/weapon/SpWeaponUnlockList.lua:25-44` | `initData()` 循环中加 `isSampleHero + bDefault` 过滤 |

### 改动代码

```lua
-- 第 25-26 行，获取 heroInfo 后包一层判断：
local heroInfo = table.deepcopy(DATA_CENTER.getHeroInfo(info.heroType)) or HERO_DATA_MGR.getHeroDefaultInfo(info.heroType)
if not (DATA_HERO_BASE.isSampleHero(heroInfo.heroType) and heroInfo.bDefault) then
    -- 原有的武器状态计算 + 插入逻辑（缩进 +1 层）
    ...
end
```

判断条件：`isSampleHero(heroType)` 为 true（是主公卡）且 `heroInfo.bDefault` 为 true（未拥有）→ 跳过，不加入列表。

## 关键决策

### 判断"是否拜师"的方案选择

- **选了**: 用 `heroInfo.bDefault` 区分是否拥有主公卡
- **原因**: 
  - 玩家拜师后服务端下发主公卡数据 → `DATA_CENTER.getHeroInfo()` 返回真实数据，无 `bDefault` 字段（nil）
  - 玩家没拜师 → `getHeroInfo()` 返回 nil → 走 `getHeroDefaultInfo()` 返回 `bDefault=true`
  - 无需额外协议，不需要知道玩家当前拜师的是哪个主公，自然区分
- **没选**: 读 `HERO_SAMPLE_DATA_MGR` 或查协议 `curSampleHeroType`（全局没有缓存这个值，只在 HeroSample 面板里存着，获取麻烦且不够直接）

### `bDefault` 不是服务端字段

- `bDefault` 是客户端 `heroDataMgr.lua:145` 在 `getHeroDefaultInfo()` 里写死的 `bDefault = true`
- 服务端真实下发的英雄数据不带这个字段 → `bDefault = nil`
- 所以 `bDefault == nil` = 玩家真拥有, `bDefault == true` = 客户端占位假数据

## 可复用模式

### 全量表和已拥有表的区别（重要）

| 数据源 | 返回什么 | 使用场景 |
|--------|----------|----------|
| `DATA_HERO_BASE.getAllUserHero()` | 本赛季**所有**英雄（配置全量表），含未拥有 | `SpWeaponUnlockList`、武器库等需要展示全部武器 |
| `DATA_CENTER.getAllHeroData()` | 玩家**已拥有**的英雄（仅服务端下发） | `HeroWeaponDetail/comWeaponListSim`、英雄列表等 |

**这是 `comWeaponListSim` 不需要做主公屏蔽的根本原因**：它用 `getAllHeroData()`，天然只走已拥有数据。

### 需要做过滤的场景

任何用 `getAllUserHero()` 遍历全量表的地方，如果想屏蔽未拥有的主公卡，都用同一模式：

```lua
if DATA_HERO_BASE.isSampleHero(heroType) and heroInfo.bDefault then
    -- 跳过：未拥有的主公卡
end
```

## 注意事项

- `SpWeaponUnlockList` 和 `HeroWeaponDetail/comWeaponListSim` 虽然都在武器详情页内，但用了**不同的数据源**，导致一个需要手动过滤一个不需要。排查列表显示差异时优先查数据源。
- `itemRenderer` 第 158 行原来的 `if not DATA_HERO_BASE.isSampleHero(heroType) then` 是用户自己加的实验性代码，已删除。过滤在数据层（`initData`）统一做，不在渲染层。
- 文件为 CRLF 行尾，缩进是**空格**不是 Tab。

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `s1/panel/weapon/SpWeaponUnlockList.lua` |
| 对比参考 | `s1/panel/weapon/HeroWeaponDetail.lua`（comWeaponListSim 数据源对比） |
| 主公判断 | `autocode/HeroBase.lua` → `isSampleHero()` (Samplehero==1) |
| bDefault 来源 | `s1/panel/hero/logic/heroDataMgr.lua:145` → `getHeroDefaultInfo()` |
| 全量表 | `autocode/HeroBase.lua:5399` → `getAllUserHero()` 返回 `allUserHeroTbl` |
| 已拥有数据 | `DATA_CENTER.getAllHeroData()` |
| 拜师数据配置 | `autocode/Season/s1/HeroSample.lua` → `DATA_HERO_SAMPLE` |

## 后续工作

- 无。改动完成且逻辑自洽。
