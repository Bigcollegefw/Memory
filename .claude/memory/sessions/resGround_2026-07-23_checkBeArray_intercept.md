---
project: resGround
date: 2026-07-23
seasons: s5~s9
description: 军屯/资源地派遣加张春华列阵拦截，通过 extraInfo 传 checkBeArray = true
related_projects:
  - project_resGround
---

# 资源地 (s5~s9) - 张春华列阵拦截

## 本次任务
在军屯采集/扫荡、内城资源地扩建/扫荡的选将流程中，添加 `checkBeArray = true` 参数，阻止被张春华列阵（`isBeArray()`）的部队被派遣。

## 改动文件

### 外城资源地 — resGround.lua
| 操作 | 文件 | 按钮 | 行 |
|------|------|------|-----|
| 改 | s5~s9 `module/scene/entity/resGround.lua` | 采集 `ORDER_MENU_JOB_COLLECT` | extraTbl 加 `checkBeArray = true` |
| 改 | s5~s9 `module/scene/entity/resGround.lua` | 扫荡 `ORDER_MENU_SWEEP_RES_GROUND` | addiExtTbl 加 `checkBeArray = true` |

### 内城资源地 — innerResGround.lua
| 操作 | 文件 | 按钮 | 行 |
|------|------|------|-----|
| 改 | s5~s9 `module/innerScene/entity/innerResGround.lua` | 扩建 `ORDER_INNER_MENU_DEVELOP_RES_GROUND` | addiExtTbl 加 `checkBeArray = true` |
| 改 | s5~s9 `module/innerScene/entity/innerResGround.lua` | 扫荡 `ORDER_INNER_MENU_RSWEEP_RES_GROUND` | addiExtTbl 加 `checkBeArray = true` |

> s1~s4 和 s1001 未改（s1~s4 无张春华列阵功能，s1001 无军屯）。

## 关键决策

### 为什么用 extraInfo 传参而不是 ORDER_MENU_CHECK_BE_ARRAY 全局表
- **选了**: 在调用方 `extraTbl` / `addiExtTbl` 里加 `checkBeArray = true`（per-call 方式）
- **原因**: 改动范围精确，只影响资源地派遣，不改 ChooseTroop 的全局配置表；且旁边已有类似字段（`isResGrd`、`checkKeepPanel`）作为参考
- **没选**: 在 ChooseTroop 的 `ORDER_MENU_CHECK_BE_ARRAY` 表加 menuIdx（因为这样会让该 menuIdx 全局生效，影响范围太大）

## 可复用模式

### checkBeArray 拦截链路
```
调用方 extraTbl.checkBeArray = true
  → openChooseTroop2() / PANEL_CHOOSE_TROOP.createPanel(..., extraTbl)
    → ChooseTroop 存为 self._extraInfo.checkBeArray
      → 选将时 line 337: self._extraInfo.checkBeArray and troopObj:isBeArray()
        → return 38082, 38082  -- 弹出"部队在列阵中不可派遣"
```

### 外城 openChooseTroop2 调用模板
```lua
openChooseTroop2(CONST.ORDER_MENU_SWEEP_RES_GROUND, function(fids, extTbl)
    return SCENE.trySweepResGround(eid, sx, sz, fids, extTbl.isAttWait, sweepCnt)
end, {
    checkBeArray = true,  -- 列阵拦截
    level=level,
    ...
})
```

### 内城 openChooseTroop2 调用模板（多了 inner 参数）
```lua
openChooseTroop2(CONST.ORDER_INNER_MENU_RSWEEP_RES_GROUND, true, function(fids, extTbl)
    return SCENE.trySweepInnerResGround(eid, level, fids, extTbl.isAttWait, sweepCnt)
end, {
    checkBeArray = true,  -- 列阵拦截
    level=level,
    ...
})
```

## 注意事项
- 外城选将用的是 `PANEL_CHOOSE_TROOP.createPanel(..., extraTbl)`（采集按钮）或 `openChooseTroop2` → `openChooseTroop` → `PANEL_CHOOSE_TROOP.createPanel(..., extraTbl)`（扫荡按钮），两种最终都会把 `addiExtTbl`/`extraTbl` 合并进 `extraTbl` 传入 ChooseTroop
- 内城 `openChooseTroop` 比外城多一个 `inner` bool 参数（`openChooseTroop(menuIdx, maxTroopNum, inner, cbFunc, addiExtTbl)`），但 `addiExtTbl` 的合并逻辑一致
- 军屯本质是 `ETYPE_RES_GROUND = 40` 资源地加 `hasJobEff() == true`（典籍技能效果），不是独立实体类型

## 关联文件
| 角色 | 路径 |
|------|------|
| 外城资源地实体 | `s*/module/scene/entity/resGround.lua` |
| 内城资源地实体 | `s*/module/innerScene/entity/innerResGround.lua` |
| 选将面板 | `s*/panel/troop/ChooseTroop.lua` |
| OrderMenu 常量 | `base/module/const.lua` |
| OrderMenu 配置 | `autocode/OrderMenu.lua` |
| 实体类型常量 | `s1/common/const.lua` |
