---
project: hero_sample
date: 2026-07-07
seasons: 仅 s1
description: 修复 findTFPosByHeroType 调用只接一个返回值导致跨编队拦截失效的 bug
related_projects:
  - project_hero_sample
---

# 拜师系统 (仅 s1) - 修复 findTFPosByHeroType 跨编队拦截失效

## 本次任务

修复 TroopEdit.lua `checkCanClickComDeployHeroCard` 中主公卡/拜师卡拦截逻辑两处只接了一个返回值、跨编队拦截失效的 bug。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | `s1/panel/troop/TroopEdit.lua` L1954-1955 | 主公卡拦截：补上 tpos 捕获 + 跨编队判断 |
| 修改 | `s1/panel/troop/TroopEdit.lua` L1964-1965 | 拜师卡拦截（循环内）：补上 tpos 捕获 + 跨编队判断 |

## 问题分析

### findTFPosByHeroType 返回两个值

```lua
function clsPanel:findTFPosByHeroType(heroType)
    -- ... 
    return fpos, tpos  -- 编队内位置, 编队号(tpos)
end
```

其他调用处（L1857-1858、L1930、L1987）都正确用了两个变量接收：
```lua
local fpos, tpos = self:findTFPosByHeroType(heroType)  -- ✅
```

### Bug 现场

主公卡拦截至 L1954-1955：
```lua
-- 改前
local fpos = self:findTFPosByHeroType(sampleHType)  -- ❌ 丢了 tpos
if fpos and fpos ~= targetPos then                     -- ❌ 只比位置号，不管编队
```

拜师卡拦截至 L1964-1965（循环内）：
```lua
-- 改前
local fpos = self:findTFPosByHeroType(ht)  -- ❌ 丢了 tpos
if fpos and fpos ~= targetPos then           -- ❌ 同上
```

### 跨编队漏拦场景

假设拜将卡已在**编队2位置3**上阵，玩家在**编队1位置3**点击部署：
- `findTFPosByHeroType(ht)` → `fpos=3, tpos=2`
- `targetPos` = 3（当前编队的目标部署位）
- 旧判断 `fpos (3) ~= targetPos (3)` → false → **不拦**（漏了！）
- 修正后 `tpos (2) ~= curTPos (1)` → true → **正确拦截**

### 修复后

```lua
-- 主公卡 (L1954-1955)
local sampleFPos, sampleTPos = self:findTFPosByHeroType(sampleHType)
if sampleFPos and (sampleTPos ~= curTPos or sampleFPos ~= targetPos) then

-- 拜师卡 (L1964-1965)
local htFPos, htTPos = self:findTFPosByHeroType(ht)
if htFPos and (htTPos ~= curTPos or htFPos ~= targetPos) then
```

## 注意事项

- `curTPos` 在函数开头 L1931 已取得，主公卡/拜师卡分支可以直接使用，不必重复获取
- s1001 也有同样的问题（两处位置完全一致），但当前不考虑修复
- s2~s9 没有主公卡/拜师卡这段逻辑，不受影响
- 判断条件 `(tpos ~= curTPos or fpos ~= targetPos)` 的语义：只要在主公卡/拜将卡在别的编队**或者**当前编队不同位置，就拦截
