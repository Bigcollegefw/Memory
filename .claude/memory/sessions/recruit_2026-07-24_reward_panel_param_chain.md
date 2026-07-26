---
project: recruit
date: 2026-07-24
seasons: s7 当前
description: RecruitReward InitFunc 重构：7个位置参数→table 传参，删除死字段；301卡池数据链路；模块注册架构
related_projects: []
---

# 招募 RecruitReward (s7) - InitFunc 重构为 table 传参 + 卡池数据链路

## 本次任务
1. 梳理 `PANEL.create(nil, "RECRUIT_REWARD", ...)` 参数含义和 301 卡池数据链路
2. **重构 `InitFunc`**：从 7 个位置参数改为 1 个 table 参数，删除死字段 `poolType`/`cbFunc`/`isWish`/`isPreview`

## 重构前后对比

### InitFunc 签名
```lua
-- 旧 (7 个位置参数，3 个死字段)
function clsPanel:InitFunc(poolType, cbFunc, seasonPoolIdx, isWish, wishPoolIdx, scriptId, isPreview)
    self._cbFunc = cbFunc           -- 存了从未用
    self._seasonPoolIdx = seasonPoolIdx
    self._curPoolType = poolType    -- ⚠️ 死字段，全文件无读取
    self._isWish = isWish           -- 被替换为 wishPoolIdx 判断
    self._wishPoolIdx = wishPoolIdx
    self._page = PAGE.HERO
    self._preView = isPreview       -- 被替换为 scriptId 判断
    if not scriptId then
        self._seasonMod = DATA_CARD_POOL_SEASON
    else
        local mod = Import(string.format("autocode/Season/%s/CardPoolSeasonMod.lua", FUNCLIB.getSeasonDir(scriptId)))
        self._seasonMod = mod
    end
end

-- 新 (1 个 table 参数，只存需要的字段)
function clsPanel:InitFunc(argm)
    self._seasonPoolIdx = argm.seasonPoolIdx
    self._wishPoolIdx = argm.wishPoolIdx
    self._page = PAGE.HERO
    self._scriptId = argm.scriptId
    if scriptId then   -- ⚠️ BUG: 应为 self._scriptId
        local mod = Import(string.format("autocode/Season/%s/CardPoolSeasonMod.lua", FUNCLIB.getSeasonDir(scriptId)))
        self._seasonMod = mod
    else
        self._seasonMod = DATA_CARD_POOL_SEASON
    end
end
```

### 判断逻辑简化
```lua
-- 旧: isWish 分支
if self._isWish then
    rateTbl = DATA_WISH_SEASON.getTavernShowTbl(self._wishPoolIdx)
else
    rateTbl = self._seasonMod.getTavernShowTbl(self._seasonPoolIdx)
end

-- 新: wishPoolIdx 存在性判断
if self._wishPoolIdx then
    rateTbl = DATA_WISH_SEASON.getTavernShowTbl(self._wishPoolIdx)
else
    rateTbl = self._seasonMod.getTavernShowTbl(self._seasonPoolIdx)
end

-- 版本号获取
-- 旧: isPreview 判断
if self._preView then
    curVersion = EX_EDITION.getPreExEditionInfo(FUNCLIB.getServerGroupId())
else
    curVersion = DATA_CENTER.getHeroSrvVer()
end

-- 新: scriptId 判断
if self._scriptId then
    curVersion = EX_EDITION.getPreExEditionVersion()
else
    curVersion = DATA_CENTER.getHeroSrvVer()
end
```

## 各调用点（已同步更新为 table 传参）

```lua
-- SubS7.lua:17 (剧本入口)
PANEL.create(nil, "RECRUIT_REWARD", {seasonPoolIdx = 301, scriptId = scriptId})

-- Recruit.lua:1604 (招募主面板)
PANEL.create(nil, "RECRUIT_REWARD", {seasonPoolIdx = self._curPoolType})

-- RecruitWish.lua:447 (心愿池)
PANEL.create(nil, "RECRUIT_REWARD", {wishPoolIdx = self._poolIdx})

-- SeasonTrendMain.lua:530 (赛季趋势)
PANEL.create(nil, "RECRUIT_REWARD", {seasonPoolIdx = cardPoolIdx})
```

## ⚠️ 发现的 Bug

**Line 24: `if scriptId then` — 引用了未定义的变量 `scriptId`**，应改为 `if self._scriptId then`。

`scriptId` 既不是参数（现在只有 `argm`），也不是局部变量，必定为 nil。这意味着 `self._seasonMod` 永远走 else 分支 = `DATA_CARD_POOL_SEASON`，不会加载剧本专属赛季的 CardPoolSeasonMod。

## PANEL.create → InitFunc 调用链

```
PANEL.create(nil, "RECRUIT_REWARD", {seasonPoolIdx = 301, scriptId = scriptId})
  │  base.lua:790
  ▼
create(parent, name, ...)         -- ... = 一个 table {seasonPoolIdx=301, scriptId=...}
  │  base.lua:799
  ▼
genPanel(parent, name, false, ...) -- base.lua:752
  │  panel:InitFunc(...)           -- base.lua:776
  ▼
RecruitReward.lua:19  clsPanel:InitFunc(argm)  -- argm = {seasonPoolIdx=301, scriptId=...}
```

## 通过 301 拿到卡池数据的完整过程

### Step 1: InitFunc 加载 seasonMod
```lua
if scriptId then   -- ⚠️ BUG 此处
    self._seasonMod = Import("autocode/Season/s<剧本>/CardPoolSeasonMod.lua")
else
    self._seasonMod = DATA_CARD_POOL_SEASON  -- 实际永远走这里
end
```

### Step 2: initData() 用 301 查数据
```lua
poolInfo   = RECRUIT_DATA_MGR.getInst():getPoolInfo(301)     -- 服务器数据
JionTime   = self._seasonMod.getTavernJionTime(301)          -- TypeRate[301].JoinTime
rateTbl    = self._seasonMod.getTavernShowTbl(301)           -- TypeRate[301].TavernShow
heroTagPool = self._seasonMod.getPoolHeroTag(301)            -- TypeRate[301].HeroTag
```

### Step 3: CardPoolSeasonMod → GetContent("TypeRate")[301]
```lua
function getTavernShowTbl(poolType)
    return GetContent("TypeRate")[poolType].TavernShow
end
-- CardPoolSeason.lua:4206
function GetContent(SheetName)
    return DataTable[SheetName] and DataTable[SheetName].Content
end
```

### Step 4: TypeRate[301] 数据结构 (CardPoolSeason.lua:4161)
```lua
[301] = {
    Comment = "征服赛季池",
    PoolType = 3,               -- HERO_POOL_TYPE.SEASON
    RewardPool = "SpSeason",
    TavernShow = {[1]={list={"SpSeason3","SpSeason2","SpSeason1"}, type=1}},
    JoinTime = {[1]=604800},
    ShowRule = {text=143110, value={"9%","4.5%","4.5%","91%","45.5%","45.5%"}},
    SeasonSign = 1,
}
```

### Step 5: 遍历 TavernShow.list → getRewardTbl
```lua
for idx, rateInfo in ipairs(rateTbl) do
    for rewardTblIdx, rewardTblName in ipairs(rateInfo.list) do  -- "SpSeason3"等
        rewardPool = self._seasonMod.getRewardTbl(rewardTblName)
        -- → rawRewardPoolTbl["SpSeason3"] (__init__ 预缓存)
        -- 按 ShowType: 1→英雄列表, 2→技能列表
    end
end
```

### Step 6: showRate() 展示概率
```lua
rule = self._seasonMod.getPoolRule(301)  -- TypeRate[301].ShowRule
```

## 模块注册架构

两层体系：`base/global.lua`(框架层) + `s*/module/global.lua`(赛季层)

| 标记 | 路径处理 | 例 |
|------|----------|----|
| `ignoreSeasonExtend = true` | 原样路径 | `EX_EDITION → autocode/ExEdition.lua` |
| `insertSeasonExtend = true` | `%s` → 赛季目录 | `DATA_CARD_POOL_SEASON → autocode/Season/sN/CardPoolSeasonMod.lua` |
| 默认 | 加 `sN/` 前缀 | `RECRUIT_DATA_MGR → sN/module/recruit/recruitDataMgr.lua` |

## 关联文件

| 角色 | 路径 |
|------|------|
| 面板（重构目标） | s7/panel/recruit/RecruitReward.lua |
| PANEL.create 定义 | base/module/fairyGUI/panel/base.lua:790 |
| genPanel | base/module/fairyGUI/panel/base.lua:752 |
| 卡池配置 Mod | autocode/Season/s7/CardPoolSeasonMod.lua |
| 卡池配置数据 | autocode/Season/s7/CardPoolSeason.lua (autogenerated) |
| 招募数据管理器 | s7/module/recruit/recruitDataMgr.lua |
| 模块注册表 | s7/module/global.lua, base/global.lua |
| 剧本入口 | base/panel/scriptFeature/SubS7.lua |
| 招募主面板 | s7/panel/recruit/Recruit.lua:1604 |
| 心愿池 | s7/panel/recruit/RecruitWish.lua:447 |
| 赛季趋势 | s7/panel/seasonTrend/SeasonTrendMain.lua:530 |

## 后续工作
- [ ] **修复 SubS7.lua:24 的 bug**: `if scriptId then` → `if self._scriptId then`，否则剧本专属赛季卡池永远不加载
