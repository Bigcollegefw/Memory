---
project: item
date: 2026-06-25
seasons: s1~s1001 通用
description: 查找武将技能经验物品(3220/3221)和觉醒技残卷(71001+)的ID与数据流
related_projects:
  - project_hero
---

# 物品 (s1~s1001 通用) - 武将技能经验 & 觉醒残卷 ID

## 本次任务

查找用于武将技能升级的"技能经验物品"和"觉醒技残卷"的物品 ID 及配置位置。

## 核心发现

### 1. 武将技能经验物品

| Item ID | 名称 | 品质 | 用途 |
|---------|------|------|------|
| **3220** | 武将技能经验 | 紫色 (Level 4) | 普通技能升级 (1~4 号位) |
| **3221** | 高级武略书 | 橙色 (Level 5) | 觉醒技能解锁/升级 (5 号位) |

**数据流**:
```
HeroSkill.lua (技能面板)
  → heroSkillDetail/upgrade.lua (升级逻辑)
    → DATA_SKILL.getSkillConstItemTbl(skillType, level)
      → Skill.lua:35068 → skillInfo.LevelItem[level]
        → 例: LevelItem[1] = {[3220]=400}  (升1级消耗400个3220)
```

**升级消耗递增** (以某技能为例):

| 等级 | 消耗 3220 数量 |
|------|---------------|
| 1→2 | 400 |
| 2→3 | 1000 |
| 3→4 | 1900 |
| 4→5 | 3100 |
| 5→6 | 4600 |
| 6→7 | 6400 |
| 7→8 | 8500 |
| 8→9 | 10900 |
| 9→10 | 13600 |

**物品配置**: [autocode/Item.lua:13981-14012](Assets/StreamingAssets/script/autocode/Item.lua#L13981-L14012)
- 3220: Kind=3, Level=4, RewardType=1, ShowAmount=1
- 3221: Kind=3, Level=5, RewardType=1, ShowAmount=1

### 2. 觉醒技残卷 (每个武将专属)

**规律**: Item ID = `71000 + (HeroId - 1000)`

| Item ID | HeroId | 武将 | SkillId | 技能提示 |
|---------|--------|------|---------|----------|
| 71001 | 1001 | 赵云 | 2005 | 七进七出 |
| 71002 | 1002 | — | 2010 | — |
| 71003 | 1003 | — | 2015 | — |
| ... | ... | ... | ... | ... |

**数据流**:
```
任意代码需要残卷 ID
  → DATA_ITEM.getSkillChipItemByHero(heroType)
    → Item.lua:19772 → heroId2SkillChipTbl[heroType]
      → 初始化时从 Item.lua HeroSkillChip Sheet 构建:
        heroId2SkillChipTbl[info.HeroId] = itemType
```

**数据表**: [autocode/Item.lua:8445](Assets/StreamingAssets/script/autocode/Item.lua#L8445) — `HeroSkillChip.Content`
- 字段: HeroId, Skillid, Icon, TargetItem, Name, Des
- Kind = 27 (残卷类型)
- Name 是语言 ID 500005，运行时动态拼接为"{技能名}残卷"格式
- 名称拼接逻辑: `Item.lua:19295` — `LANGUAGE.getStringById(itemInfo.Name, LANGUAGE.getStringById(DATA_SKILL.getSkillNameByType(itemInfo.Skillid)))`

### 3. 觉醒技能升级中的残卷使用

在 `upgrade.lua:269` 中，觉醒技能解锁时有两个消耗选项：

```lua
-- 优先用 3221 高级武略书
local skillCostTbl = DATA_SKILL.getSkillConstItemTbl(skillType, lv)
-- 如果 3221 不够，可改用残卷 (71001 等)
local skillCostTbl2 = DATA_SKILL.getSkillConstItemTbl(skillType, 1)
local bUseSkillChip = not bEnough and bEnough2  -- 高级武略书不够就用残卷
```

## 改动文件

本次为纯查询，无代码改动。

## 关联文件

| 角色 | 路径 |
|------|------|
| 物品配置 | `autocode/Item.lua` |
| 技能消耗配置 | `autocode/Skill.lua` |
| 技能升级逻辑 | `s1/panel/hero/logic/heroSkillDetail/upgrade.lua` |
| 技能面板 | `s1/panel/hero/HeroSkill.lua` |
| 常量定义 | `s1/common/const.lua` |
| 物品查询函数 | `autocode/Item.lua` (`getSkillChipItemByHero`, `isHeroSkillChip`) |
