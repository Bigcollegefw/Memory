---
project: hero_sample
date: 2026-07-12
seasons: s1~s1001 通用
description: 专武图标显示为通用武器图标 — 需同时改数据API和路径函数，两处缺一不可
related_projects:
  - project_hero_sample
---

# 拜师系统 (s1~s1001 通用) - 专武图标 API 修复

## 本次任务
HeroSample 面板的 `updateWeapon` 显示专武图标错误：显示了通用武器(弓/枪/刀/剑)图标而非英雄专属专武图标。修复涉及**两处改动**，只改一处会报资源找不到。

## 改动文件

| 操作 | 文件路径 | 行号 | 说明 |
|------|----------|------|------|
| 已改 | `s1/panel/heroSample/HeroSample.lua` | L211 | 数据API: `getCommonWeaponInfoByHeroType` → `getBlueprintInfoByHeroType` |
| 已改 | `s1/panel/heroSample/HeroSample.lua` | L213 | 路径函数: `getHeroWeaponIconPath` → `getSpWeaponIconPath` |
| 未改 | `s1001/panel/heroSample/HeroSample.lua` | L195-197 | 同样问题，用户回头自己改 |

## 踩坑记录：修复必须改两处

**第一轮修复**只改了数据 API，`getHeroWeaponIconPath(1001)` → `assets/res/ui/heroweapon/icon/1001.png` → **资源找不到报错**。

原因：专武图标(Icon=1001+)放在 `spweapon/icon/` 子目录，不在 `heroweapon/icon/`。

### DATA_BASE_WEAPON 三个路径函数的对应关系

```lua
-- uifunclib.lua
getHeroWeaponIconPath(iconId)  → "assets/res/ui/heroweapon/icon/{iconId}.png"        -- 通用武器图标(Icon 1~15)
getSpWeaponIconPath(iconId)    → "assets/res/ui/heroweapon/spweapon/icon/{iconId}.png" -- 专武图标(Icon 1001+)
getHeroWeaponImgPath(imgId)    → "assets/res/ui/heroweapon/img/{imgId}.png"            -- 专武大图(Img 1001+)
```

### DATA_BASE_WEAPON 两个查询 API 的对应关系

| API | 返回表 | Icon 示例 | 路径函数 | 最终路径 |
|-----|--------|-----------|----------|----------|
| `getCommonWeaponInfoByHeroType` | CommonWeapon | Icon=2 | `getHeroWeaponIconPath` | `heroweapon/icon/2.png` (枪) |
| `getBlueprintInfoByHeroType` | HeroSpWeapon | Icon=1001 | `getSpWeaponIconPath` | `heroweapon/spweapon/icon/1001.png` (赵云专武) |

**API 和路径函数是一一配对的，换了 API 就必须换路径函数。**

### HeroDetail.lua 中的正确参考写法

```lua
-- L188-192: 有专武 → SpWeapon=1
weapon:setControllerIndex("SpWeapon", 1)
local spWeaponInfo = DATA_BASE_WEAPON.getBlueprintInfoByHeroType(heroType)
weapon:getWidgetChild("loaderWeapon"):setUrl(UI_FUNCLIB.getSpWeaponIconPath(spWeaponInfo.Icon))

-- L206-209: 无专武 → SpWeapon=0
weapon:setControllerIndex("SpWeapon", 0)
weapon:getWidgetChild("loaderWeapon"):setUrl(UI_FUNCLIB.getHeroWeaponIconPath(commonWeaponInfo.Icon))
```

### 完整调用链对比

**旧代码（显示通用武器图标）：**
```
getCommonWeaponInfoByHeroType(1001) → CommonWeapon[2]={Icon=2, Name=80003}
  → getHeroWeaponIconPath(2) → "heroweapon/icon/2.png"  ← 枪图标
```

**新代码（显示专武图标）：**
```
getBlueprintInfoByHeroType(1001) → HeroSpWeapon[101]={Icon=1001, Name=81001}
  → getSpWeaponIconPath(1001) → "heroweapon/spweapon/icon/1001.png"  ← 赵云专武
```

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `s1/panel/heroSample/HeroSample.lua` |
| 参考写法 | `s1/panel/hero/HeroDetail.lua` L188-209 |
| 数据源 | `autocode/HeroWeaponBase.lua` |
| 路径函数 | `s1/module/uifunclib.lua` L1222-1232 |
