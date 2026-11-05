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
| `ORDER_INNER_MENU_SWITCH_RES_GROUND` | 类型转换 |
| `ORDER_INNER_MENU_OCC_RANK` | 攻占排行榜（跳 RANK 首占榜，≥6级显示，仅 s8） |

外城另有 `ORDER_MENU_OCC_RANK = 301` 攻占排行榜（≥6级显示，仅 s8），插在 getBtnConfTbl 尾部三态（己方/敌方/无主）统一生效。军屯 = 己方资源地 + hasJobEff，与普通资源地同路径，不特殊处理（已确认）。

## OrderMenu 新增按钮流程
1. 策划 OrderMenu 表加行（Outside=外城 / Inside=内城，id 独立）→ autocode 导出
2. `base/module/const.lua` 加常量
3. 实体脚本 getBtnConfTbl: 外城 `genBtnConf` + 注册 `menu.lua BTN_SORT_RANK` 排序；内城 `genInnerBtnConf`，内城菜单 `sortBtn=false` 按插入顺序显示、**无需**排序表
4. 图标: `assets/res/ui/scenebtnicon/<BtnIcon>`（fileInfo.lua 打包清单，不手改）

菜单 FGUI 三件套与"按钮下小字提示条"（军屯精力/冷却条=extInfo.jobInfo→Menu/ComClassics）见 scene_menu 模块 [project_scene_menu.md](project_scene_menu.md)「clsMenu 的 FGUI 三件套」节。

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
- [resGround_2026-08-17_occ_rank_button.md](sessions/resGround_2026-08-17_occ_rank_button.md) — 攻占排行榜跳转按钮 + Rank 等级页签定位，含 _rglevReady 三轮时序踩坑 (s8)
