---
project: recruit
date: 2026-07-27
seasons: s3 (RecruitReward/reward.lua)；HeroBase.lua 全局通用
description: s3 RecruitReward 预览未来赛季武将 + 点击技能卡跳转特殊技能详情；HeroBase 放开赛季过滤
related_projects:
  - project_hero
---

# 招募 RecruitReward (s3) - 预览未来赛季武将 + 技能卡跳转特殊技能

## 本次任务
让 s3 赛季通过 RecruitReward 能预览到后续赛季（如 s7 许褚 1014、1045 等）的武将/技能，且点击技能卡能跳转到 HeroCamp 的特殊技能（SPECIAL_SKILL_SLOT）详情页。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | autocode/HeroBase.lua:5373-5375 | 导师改：isClientG 分支放开 allHeroTbl 赛季过滤 |
| 修改 | s3/panel/recruit/RecruitReward.lua:248 | updateSkillCard 点击 TYPE.MY → TYPE.REWARD + slotIdx |
| 修改 | s3/panel/hero/logic/heroCamp/reward.lua:27 | init 签名加 slotIdx + onPanelAniInOver 跳技能页 |

## 关键决策

### 决策1：HeroBase 放开 allHeroTbl（而非 allUserHeroTbl）
- **选了**: 只改 `__init__()` 的 isClientG 分支，让 `allHeroTbl`（全英雄表）不再按赛季过滤
- **原因**: RecruitReward 预览武将卡走 `getHeroInfoByType(heroType)` 单查（查 allHeroTbl），放开后未来赛季英雄能查到
- **没选**: 同时改 `initSrvHero()` 的 allUserHeroTbl —— 因为 allUserHeroTbl 有独立赛季过滤兜底，英雄列表（HeroList 用它）不会泄露未来英雄。导师精准只放开 allHeroTbl，实现"单查能查到、列表不泄露"

### 决策2：技能卡点击用 TYPE.REWARD（而非 TYPE.MY）
- **选了**: `PANEL_HERO_CAMP.show(TYPE.REWARD, {itemInfo.HeroId, nil, CONST.SPECIAL_SKILL_SLOT})`
- **原因**: HeroCamp.switchLogicObj 对 `pType == TYPE.MY` 不调 `tryGenHeroObj`（不加载英雄3D模型）；非 MY（REWARD）走 else 分支会 `tryGenHeroObj(heroType)` 加载模型。REWARD 能显示武将模型
- **没选**: TYPE.MY —— 不加载模型，且 MY 依赖玩家拥有数据，玩家没未来武将时技能页空

### 决策3：reward.lua 加 slotIdx 跳技能页
- **选了**: 给 reward.lua 的 init 加 slotIdx 参数 + onPanelAniInOver 事件跳 PAGE.SKILL
- **原因**: REWARD logic 的 init 原签名只接 `(heroType, heroInfo)`，不处理 slotIdx；且 updatePageBtns 默认走 `btnAll:callTouchUpFunc()` 进 PAGE.DETAIL。要让技能卡点击默认跳特殊技能页，必须自己加跳转逻辑
- **没选**: 用 TYPE.MY 的现成 slotIdx 处理 —— MY 不加载模型，满足不了"看到武将"

## 可复用模式

### HeroCamp 三种 logic 的区别
```lua
TYPE = { MY = 1, REWARD = 2, PREVIEW = 3 }
[TYPE.MY]     = HERO_CAMP_MY.clsObj       -- 玩家拥有数据 + 英雄列表(getAllUserHero)，不加载模型
[TYPE.REWARD] = HERO_CAMP_REWARD.clsObj   -- 默认数据(getHeroDefaultInfo)，加载模型，无英雄列表
[TYPE.PREVIEW]= HERO_CAMP_PREVIEW.clsObj  -- 预览型
```

### switchLogicObj 的模型加载分支（关键！）
```lua
-- HeroCamp.lua switchLogicObj
if pType == TYPE.MY then
    -- 不调 tryGenHeroObj（MY 不加载3D模型）
else
    self:tryGenHeroObj(params[1])   -- REWARD/PREVIEW 加载英雄3D模型
end
```
**坑**: 想在 HeroCamp 显示武将3D模型，必须用非 MY 类型。

### slotIdx 跳技能页模式（从 MY 移植到 REWARD）
```lua
function clsObj:init(heroType, heroInfo, slotIdx)
    ...
    self._slotIdx = slotIdx
    ...
    self:registerHookEvent(HOOK.HookType.onPanelAniInOver, function(self, panelName)
        if panelName ~= panel:getPanelName() then return end
        if self._slotIdx then
            panel:switchPage(PAGE.SKILL, self._heroInfo, self._slotIdx)
            self._slotIdx = nil
            self:getPanel():gMask_tryRemoveGMask()
        end
    end)
    self:updatePanel(self._heroInfo)
end
```

### HeroBase 双表设计
| 表 | 构建函数 | 客户端赛季过滤 | 用途 |
|----|----------|----------------|------|
| allHeroTbl | `__init__()` | 导师放开（不再过滤） | 全英雄，按 heroType 单查 |
| allUserHeroTbl | `initSrvHero()` | 仍按 `HeroSeason<=getCurSeason()` 过滤 | 玩家拥有英雄列表（HeroList 用） |

## 注意事项 / 踩坑

### 坑1：HeroBase 按 HeroSeason 过滤
许褚 `HeroSeason=7`，s3 下 `__init__` 原逻辑 `7 <= 3` 不成立 → 不进 allHeroTbl → `getHeroInfoByType` 返回 nil → 崩 `nil.HeroRarity`。导师改动解决。

### 坑2：extGLoader 不是 Component
[HeroCamp.lua:571](Assets/StreamingAssets/script/s7/panel/hero/HeroCamp.lua#L571) `comName = self:getWidgetChild("n1377")` 取到的是 extGLoader（不是 Component），没有 `getWidgetChild` 方法，`comName:getWidgetChild("txtHeroName")` 崩。FGUI 结构与代码预期不符（n1377 应是含 txtHeroName 的 Component）。**已另修**。

### 坑3：预览武将卡的资源是通用目录（不会崩资源）
RecruitReward 传 `ignoreAdorn=true` → setHeroCardWithAni 走 else 分支，只加载头像 `assets/res/ui/hero/big/<icon>.png`（通用 UI 目录，非赛季分包 sN），许褚头像 1014.png 已打包。预览场景不会"数据崩转资源崩"。

### 坑4：MY logic 有 getHeroInfo 兜底（不报错但空）
[my.lua:225](Assets/StreamingAssets/script/s3/panel/hero/logic/heroCamp/my.lua#L225) `DATA_CENTER.getHeroInfo(heroType) or HERO_DATA_MGR.getHeroDefaultInfo(heroType)` —— 玩家没拥有时回退默认数据，heroInfo 始终非 nil。所以"看不到资源但不报错"。

### 坑5：PREVIEW logic 也可能不支持 slotIdx
reward.lua 的 init 原本只接 (heroType, heroInfo)，PREVIEW 同理。要跳技能页需手动加 slotIdx 逻辑（本次只改了 REWARD）。

## 关联文件

| 角色 | 路径 |
|------|------|
| 改动：RecruitReward 技能卡点击 | s3/panel/recruit/RecruitReward.lua:248 |
| 改动：reward.lua init 接 slotIdx | s3/panel/hero/logic/heroCamp/reward.lua:27 |
| 改动：HeroBase 放开过滤 | autocode/HeroBase.lua:5370 (__init__) |
| HeroCamp logic 分发 | s3/panel/hero/HeroCamp.lua:231 (switchLogicObj), :614 (show) |
| MY logic（slotIdx 参考来源） | s3/panel/hero/logic/heroCamp/my.lua:225,299 |
| 武将卡渲染 | s3/module/uifunclib.lua:1368 (setHeroCard), :1299 (setHeroCardBase) |
| 头像路径 | base/module/uifunclib.lua:2444 (setHeroCardWithAni), s3/module/uifunclib.lua:1206 (getHeroIconPath) |
| 英雄列表数据源（验证不泄露） | s3/panel/hero/HeroList.lua:73 (getAllUserHero) |
| 英雄拥有表构建 | autocode/HeroBase.lua:5426 (initSrvHero) |
