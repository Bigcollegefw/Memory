---
project: resGround
seasons: s1~s9, s1001
---

# 资源地 (Resource Ground)

## 核心概念

### 实体类型

| 常量 | 值 | 说明 |
|------|-----|------|
| `ETYPE_RES_GROUND` | 40 | 外城资源点 |
| `ETYPE_RESGRD_FORCE` | 41 | 资源地 NPC 守军 |
| `ETYPE_INNER_RESGRD` | 136 | 内城资源地 |

### 实体脚本

| 场景 | 路径 | 类名 |
|------|------|------|
| 外城 | `module/scene/entity/resGround.lua` | `clsResGd` |
| 内城 | `module/innerScene/entity/innerResGround.lua` | `clsInnerResGd` |

### 军屯 (JunTun)
军屯不是独立实体类型。它是资源地被典籍技能 `CONST.JOB_SKILL.SET_RES_GRD` 施加效果后的状态：
- `hasJobEff()` 返回 `true` 表示已建设为军屯
- 判断依据: `self._shareEffType == COMMON_CONST.COLL_SHARE_RESGRD.JOB_EFF`

## 外城 OrderMenu 按钮

| 常量 | 值 | 说明 | 出现条件 |
|------|-----|------|----------|
| `ORDER_MENU_JOB_SET_RES_GRD` | 196 | 建设军屯 | 己方 + 未建设 + 已学典籍 |
| `ORDER_MENU_JOB_COLLECT` | 197 | 采集 | 己方/盟友 + 已建设 |
| `ORDER_MENU_SWEEP_RES_GROUND` | 169 | %s倍扫荡 | 己方资源地 |
| `ORDER_MENU_HOARD` | 142 | 屯田 | 己方 |
| `ORDER_MENU_DEVELOP_RSG` | 225 | 开发资源地 | - |

## 内城 OrderMenu 按钮

| 常量 | 说明 |
|------|------|
| `ORDER_INNER_MENU_DEVELOP_RES_GROUND` | 扩建 |
| `ORDER_INNER_MENU_RSWEEP_RES_GROUND` | 扫荡 |

## 派遣链路

### 外城
```
resGround.lua: getBtnConfTbl()
  → openChooseTroop2(menuIdx, cbFunc, addiExtTbl)
    → openChooseTroop(menuIdx, maxTroopNum, cbFunc, addiExtTbl)
      → PANEL_CHOOSE_TROOP.createPanel(..., extraTbl)  -- addiExtTbl 合并入 extraTbl
```

### 内城（比外城多一个 `inner` 参数）
```
innerResGround.lua: getBtnConfTbl()
  → openChooseTroop2(menuIdx, inner=true, cbFunc, addiExtTbl)
    → openChooseTroop(menuIdx, maxTroopNum, inner=true, cbFunc, addiExtTbl)
      → PANEL_CHOOSE_TROOP.createPanel(..., extraTbl)
```

## 相关会话
- [resGround_2026-07-23_checkBeArray_intercept.md](sessions/resGround_2026-07-23_checkBeArray_intercept.md) — 军屯/资源地派遣加张春华列阵拦截 (s5~s9)
