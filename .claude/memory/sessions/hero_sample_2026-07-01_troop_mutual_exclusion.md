---
project: hero_sample
date: 2026-07-01
seasons: s1 通用（autocode 仅 s1/s1001 有 HeroSample.lua；TroopEdit.lua 跨 s1~s9）
description: 编队时师徒卡（主公卡↔拜将卡）互斥拦截 + 拖拽替换放行
related_projects:
  - project_hero
---

# 拜师系统 (s1) - 编队师徒卡互斥拦截

## 本次任务

在 TroopEdit.lua 编队上阵时，主公卡和对应拜将卡不能同时上任何编队（互斥）。但如果拖拽一张卡直接替换对应的师徒卡（同槽位互换），允许放行。拦截提示 ID: 33461。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `autocode/Season/s1/HeroSample.lua` | 修 `isSampleHType` 参数大小写 bug（`Key`→`key`）；新增 `getHeroTypesBySampleHType` 反查方法 |
| 改 | `s1/panel/troop/TroopEdit.lua` | `checkCanClickComDeployHeroCard`：新增师徒卡互斥检查；`onComDeployHeroCardTouchEnd`：`hitPos` 提前计算并传入 check |

## 术语澄清

| 术语 | 值示例 | 来源 |
|------|--------|------|
| 主公卡 | 2031, 2045 | `BS_Hero[1001].Type1.HeroType` / `.Type2.HeroType` |
| 拜将卡 | 1001, 1002 | `BS_Hero` 的 key（配置模板 ID） |

主公卡是实际可上阵的英雄类型；拜将卡是 BS_Hero 配置表的 key，**同时也是可上阵的英雄类型**。

## 关键决策

### 1. 拜将卡→主公卡反查方法

- **选了**: 新增 `getHeroTypesBySampleHType(sampleHType)` 返回 `{Type1.HeroType, Type2.HeroType}`
- **原因**: `heroTypeToSampleHType` 只能主公→拜将单向查；互斥检查需要双向查
- **位置**: HeroSample.lua，紧接 `isSampleHType` 之后

### 2. 替换放行判断：不能用 `_edit_pos`，必须传 `targetPos`

- **选了**: 在 `onComDeployHeroCardTouchEnd` 中提前计算 `hitPos`，作为第4参数 `targetPos` 传入 `checkCanClickComDeployHeroCard`
- **原因**: `_edit_pos` 仅在进入编辑模式时赋值（1032行），拖拽过程中不更新。拖到不同槽位时 `_edit_pos` ≠ 实际目标 `hitPos`，导致用 `_edit_pos` 判断替换会误拦或误放行
- **`_edit_pos` 生命周期**: 点击槽位进入编辑 → 赋值（1032行）；退出编辑 → 清为 `INVALID_EDIT_POS`（1042行）；拖拽过程不修改
- **`hitPos` 计算**: click 时 = `self._edit_pos`；drag 时 = `IDX_2_POS[hitIdx]`

### 3. 互斥判断逻辑

```
主公卡(2031)上阵:
  查拜将卡(1001)是否已编队 → fpos == targetPos → 替换放行 ✅
                          → fpos != targetPos → 拦截 33461 ❌

拜将卡(1001)上阵:
  查主公卡(2031/2045)是否已编队 → 同上
```

## 可复用模式

### HeroSample 数据映射关系

```lua
-- BS_Hero[1001] = { Type1 = {HeroType=2031,...}, Type2 = {HeroType=2045,...} }
-- __init__() 构建:
sampleHeroTbl[2031] = Type1 data        -- heroType → 拜将卡数据
heroTypeToSampleHType[2031] = 1001      -- heroType → 拜将卡 key
-- 新增反查:
getHeroTypesBySampleHType(1001) → {2031, 2045}
```

### 编队全局搜索模式

```lua
-- TROOP_DATA_MGR.getInst():findPosByHeroType(heroType) → fpos, tpos
--   搜索所有已保存编队
-- self:getDataObj():findPosByHeroType(heroType) → fpos
--   搜索当前编辑中的编队（proxy，含未保存修改）
-- clsPanel:findTFPosByHeroType(heroType) → fpos, tpos
--   封装：先全局搜，非本队或未找到再搜当前 proxy
```

## 注意事项

- **Lua 大小写敏感**: 参数 `Key`（大写K）和变量 `key`（小写k）是不同的，`isSampleHType(Key)` 里用 `tbl[key]` 永远 nil → 函数永远返回 false
- **Edit 工具匹配失败**: HeroSample.lua 和 TroopEdit.lua 均出现 Edit 匹配不上（可能是编码问题），最终改为直接告知用户改动内容
- **`checkCanClickComDeployHeroCard` 调用在 `hitPos` 确定之前**: 1710行调用 check，1726行才算 hitPos → 不改顺序的话 check 内不知道目标位置
- **`targetPos` 为 nil 时的兜底**: 条件 `fpos ~= targetPos` 在 targetPos 为 nil 时恒为 true（fpos 非 nil），默认拦截，安全

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `autocode/Season/s1/HeroSample.lua` |
| 直接修改 | `s1/panel/troop/TroopEdit.lua` |
| 全局模块声明 | `s1/module/global.lua` (line 40: DATA_HERO_SAMPLE 懒加载) |
| 编队数据管理 | `s1/module/troop/troopDataMgr.lua` |
| 编队编辑代理 | `s1/module/troop/troopEditProxy.lua` |
| 编队编辑库 | `s1/module/troop/troopEditLibrary.lua` |
| 英雄数据 | `s1/module/data/dataCenter.lua` (getHeroInfo) |
| 拜师面板 | `s1/panel/heroSample/HeroSample.lua` |

## 后续工作

- [ ] 用户需手动应用 TroopEdit.lua 的两处改动（`onComDeployHeroCardTouchEnd` 提前 hitPos + `checkCanClickComDeployHeroCard` 加 targetPos 参数）
- [ ] 确认 HeroSample.lua 的 `isSampleHType` bug 已修 + `getHeroTypesBySampleHType` 已加
