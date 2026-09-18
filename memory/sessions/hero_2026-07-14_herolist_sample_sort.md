---
project: hero
date: 2026-07-14
seasons: s1 + s1001
description: HeroList 已获得武将列表排序：主公卡未上阵时提到新武将之后、其他未上阵之前
related_projects:
  - project_hero
  - project_hero_sample
---

# HeroList 主公卡排序调整 (s1 + s1001)

## 本次任务

HeroList 已获得武将列表中，主公卡未上阵时按稀有度/heroType 排到很后面。改为上阵武将 → 新武将 → 主公卡 → 其他未上阵。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | `s1/panel/hero/HeroList.lua` | `filterHeroList()` 中 `sortOwnHeroInfoList` 后加四组重排逻辑 |
| 修改 | `s1001/panel/hero/HeroList.lua` | 同上 |

## 排序链路

```
filterHeroList(list1) 
  → sortOwnHeroInfoList (funclib.lua)   ← 原始排序：上阵 > newTag > 稀有度 > 品阶 > 星级 > heroType
  → 四组重排（新增）                    ← 上阵 > 新武将 > 主公卡 > 其他未上阵
  → merge list0+list1+list2
  → splitOwnHeroList                   ← 按 isDefaultHero 重分给渲染
```

**关键认识**：主公卡拜师后已拥有，`bDefault` 不为 true，`isDefaultHero` 返回 false，所以已在 list1（已获得）中，不在 list2（未获得卡片）。

## 核心改动（四组重排）

在 `sortOwnHeroInfoList(list1)` 之后插入：

```lua
-- 拆四组
local deployed, newHeroes, sampleHeroes, others = {}, {}, {}, {}
local troopMgr = TROOP_DATA_MGR.getInst()
for _, info in ipairs(list1) do
    local fPos = troopMgr:findPosByHeroType(info.heroType)  -- nil = 未上阵
    if fPos then
        table.insert(deployed, info)       -- 上阵
    elseif info.newTag then
        table.insert(newHeroes, info)       -- 新武将
    elseif DATA_HERO_BASE.isSampleHero(info.heroType) then
        table.insert(sampleHeroes, info)    -- 主公卡（提到这里）
    else
        table.insert(others, info)          -- 其余未上阵
    end
end
-- 拼回：上阵 → 新武将 → 主公卡 → 其他
list1 = {}
for _, info in ipairs(deployed) do table.insert(list1, info) end
for _, info in ipairs(newHeroes) do table.insert(list1, info) end
for _, info in ipairs(sampleHeroes) do table.insert(list1, info) end
for _, info in ipairs(others) do table.insert(list1, info) end
```

## 关键决策

### 分支顺序：newTag 在 isSampleHero 前

`elseif` 互斥链中 `info.newTag` 在 `isSampleHero` 前，保证：

| 主公卡状态 | 命中分支 | 位置 |
|-----------|---------|------|
| 上阵了 | `fPos` → deployed | 最前面，和其他上阵一起 |
| 没上阵 + 是新卡 | `newTag` → newHeroes | 和新武将混在一起 |
| 没上阵 + 已看过 | `isSampleHero` → sampleHeroes | 新武将之后，普通卡之前 |

## 可复用模式

**排序后二次分组重排**：先调标准排序函数，再按业务优先级拆分重组。不改标准排序函数本身，避免影响其他调用方。

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `s1/panel/hero/HeroList.lua` |
| 直接修改 | `s1001/panel/hero/HeroList.lua` |
| 排序函数 | `s1/module/funclib.lua` → `sortOwnHeroInfoList()` |
| 主公卡识别 | `autocode/HeroBase.lua` → `isSampleHero(heroType)` |
| 主公卡数据 | `autocode/Season/s1/HeroSample.lua` |
