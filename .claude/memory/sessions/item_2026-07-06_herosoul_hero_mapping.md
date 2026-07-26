---
project: item
date: 2026-07-06
seasons: s1~s1001 通用
description: HeroSoul 物品与英雄的双向映射关系 — Item.HeroSoul.HeroId 和 HeroBase.HeroSoulID
related_projects:
  - project_item
---

# 物品系统 (s1~s1001 通用) - HeroSoul ↔ 英雄映射

## 本次任务
追溯 ItemBag 中 HeroSoul 物品通过什么字段找到对应武将。

## 结论：两条路径，两个表各配各的

### 路径 1：HeroSoul 物品 → 英雄（正向）

**函数**: `DATA_ITEM.getItemByHeroSoulTbl(itemType)` → [autocode/Item.lua:23211](Assets/StreamingAssets/script/autocode/Item.lua#L23211)

```lua
function getItemByHeroSoulTbl(itemType)
    local tbl = GetContent("HeroSoul")   -- Item.HeroSoul.Content
    return tbl[itemType] and tbl[itemType].HeroId
end
```

**数据源**: Item 表的 `HeroSoul` Sheet，每个道具配 `.HeroId` 字段指向英雄。

例如: `Item.HeroSoul.Content[41001].HeroId = 1001`

### 路径 2：英雄 → HeroSoul 物品（反向）

**函数**: `DATA_HERO_BASE.getHeroSoulIdByType(heroType)` → [autocode/HeroBase.lua:5359](Assets/StreamingAssets/script/autocode/HeroBase.lua#L5359)

```lua
function getHeroSoulIdByType(heroType)
    return getHeroInfoByType(heroType).HeroSoulID
end
```

**数据源**: HeroBase 表，每个英雄配 `.HeroSoulID` 字段指向对应的 HeroSoul 道具 itemType。

### ItemBag.lua 中的实际使用

| 位置 | 方向 | 代码 |
|------|------|------|
| [btnUse 点击:1118](Assets/StreamingAssets/script/s1/panel/Item/ItemBag.lua#L1118) | HeroSoul → 英雄 | `local heroType = DATA_ITEM.getItemByHeroSoulTbl(itemType)` → 跳转英雄营地 |
| [HeroDataChange hook:283](Assets/StreamingAssets/script/s1/panel/Item/ItemBag.lua#L283) | 英雄 → HeroSoul | `local type = DATA_HERO_BASE.getHeroSoulIdByType(heroType)` → 刷新道具显示 |

## 关键决策
无代码改动，纯知识追溯。

## 可复用模式

查询英雄相关道具与英雄的映射关系时，检查两个方向：
1. Item 表对应 Sheet 的 `HeroId` 字段（道具 → 英雄）
2. HeroBase 表的 `HeroSoulID` / 类似字段（英雄 → 道具）

这个模式同样适用于其他英雄道具类型（HeroSkill、HeroSkillChip 等）。

## 关联文件
| 角色 | 路径 |
|------|------|
| 正向映射定义 | `autocode/Item.lua` → `getItemByHeroSoulTbl()` |
| 反向映射定义 | `autocode/HeroBase.lua` → `getHeroSoulIdByType()` |
| 背包使用入口 | `s1/panel/Item/ItemBag.lua` → `btnUse` 点击处理 |
| 背包刷新 | `s1/panel/Item/ItemBag.lua` → `HeroDataChange` hook |
