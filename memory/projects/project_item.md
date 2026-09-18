---
name: project_item
description: 物品系统 — 物品ID查询、英雄技能消耗品、觉醒残卷、数据配置位置 (s1~s1001 通用)
type: project
---

# 物品系统 (s1~s1001 通用)

## 核心物品 ID 速查

### 英雄技能相关

| Item ID | 名称 | 用途 |
|---------|------|------|
| 3220 | 武将技能经验 | 普通技能升级消耗 (1~4号位) |
| 3221 | 高级武略书 | 觉醒技能解锁/升级 (5号位) |
| 71001+ | {技能名}残卷 | 每个武将专属，71001=赵云，规律: `71000 + (HeroId - 1000)` |

### 查询 API

```lua
-- 技能升级消耗物品 (返回 {itemType: count})
DATA_SKILL.getSkillConstItemTbl(skillType, level)

-- 英雄觉醒残卷物品 ID
DATA_ITEM.getSkillChipItemByHero(heroType)

-- 判断是否为残卷类型
DATA_ITEM.isHeroSkillChip(itemType)

-- 获取物品名
DATA_ITEM.getItemNameByType(itemType)
```

## 关键数据表

| 表名 | 位置 | 说明 |
|------|------|------|
| Item | `autocode/Item.lua` | 所有物品配置，含多个 Sheet |
| HeroSkillChip | Item.lua 内 Sheet | 英雄残卷映射 (HeroId → itemType) |
| Skill.LevelItem | `autocode/Skill.lua` | 技能升级消耗物品及数量 |

## 物品配置字段

HeroSkillChip 表的典型字段:
- `HeroId` — 英雄ID
- `Skillid` — 对应觉醒技能ID
- `Name` — 语言ID (动态拼接为"{技能名}残卷")
- `Des` — 描述语言ID
- `Kind = 27` — 残卷类型标识
- `TargetItem` — 目标物品

## 名称动态拼接

英雄技能物品和残卷的名称是动态拼接的 (`Item.lua:19295`):
```lua
LANGUAGE.getStringById(itemInfo.Name, LANGUAGE.getStringById(DATA_SKILL.getSkillNameByType(itemInfo.Skillid)))
```
效果: `残卷(七进七出)` 或 `七进七出残卷`

## 英雄相关道具查询方式

| 道具类型 | Item Sheet | 查询函数 | 返回 |
|----------|-----------|----------|------|
| HeroSoul (英雄魂) | HeroSoul | `DATA_ITEM.getItemByHeroSoulTbl(itemType)` | HeroId |
| HeroSkill (技能书) | HeroSkill | `DATA_ITEM.getItemInfoByType(itemType).HeroId` | HeroId |
| HeroSkillChip (残卷) | HeroSkillChip | `DATA_ITEM.getItemInfoByType(itemType).HeroId` | HeroId |

**反向查询 (英雄 → 道具)**:

| 英雄类型 | 函数 | 返回 |
|----------|------|------|
| HeroSoul 道具 itemType | `DATA_HERO_BASE.getHeroSoulIdByType(heroType)` → `HeroBase.Content[heroType].HeroSoulID` | itemType |

**注意**: 配置表中的 `HeroId` 指向的 heroType 决定了背包"使用"时跳转到哪个英雄。对于 HeroSample 主公卡道具，HeroId 必须指向主公卡 heroType，不能指向拜将卡。

## 相关会话

- [item_2026-06-25_skill_exp_chip_ids.md](../sessions/item_2026-06-25_skill_exp_chip_ids.md) — 武将技能经验物品ID和觉醒残卷ID查询
- [herosample_2026-07-02_item_heroid_mismatch.md](../sessions/herosample_2026-07-02_item_heroid_mismatch.md) — 主公卡道具 HeroId 错配导致背包使用跳转错误英雄
- [item_2026-07-06_herosoul_hero_mapping.md](../sessions/item_2026-07-06_herosoul_hero_mapping.md) — HeroSoul↔英雄双向映射关系 (HeroId + HeroSoulID)
