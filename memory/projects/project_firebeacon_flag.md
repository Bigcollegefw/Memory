---
name: project_firebeacon_flag
description: 烽火台眼/联盟烽火台 Flag 实体辨析 (全赛季 grdFlag.lua，ETYPE_FLAG=87，isFirst 区分眼与普通)
type: project
---

# 烽火台眼 / 联盟烽火台 Flag (全赛季)

> MEMORY.md 原有本条索引但文件丢失（悬空），2026-12-07 按核实事实重建。内容来自补给点排查会话（见下方相关会话），只覆盖实体类型辨析；isFirst 字段在 s9 核实。

## 核心事实
- **烽火台眼和普通烽火台是同一个实体类型** `ETYPE_FLAG = 87`（const 注释"领地旗子"），脚本 `s*/module/scene/entity/grdFlag.lua`，s1~s10 都有
- 区分字段：服务端下发 `oci.isFirst` → `self._isFirst`（grdFlag.lua `__init__`）
  - `_isFirst` 为 true → 模型 `assets/res/unit/builds/wilds/fenghuo_002`、名字 Language 69062「烽火台眼」
  - 否则 → 普通烽火台模型、`UI_FUNCLIB.getEtypename` 通用名
  - 有联盟装扮 `_adornId > 0` 时模型走 `DATA_UNION_DRESS.getUnionDressKindByModle(2/3, adornId)`
- 拖动派遣、补给等逻辑**不区分**眼/普通，都走 `TROOP_DISPATCH_FUNC[ETYPE_FLAG]`
- 规则文案 Language 14.lua:4643：联盟烽火台分为烽火台眼和普通烽火台；烽火台眼提供初始领地、每盟最多 1 个、只能建在出生州 1 级城指定范围内（14.lua:4645）；联盟无城池且人数不足时烽火台眼**失效**（14.lua:4654）
- 失效标记：`self._invalid = oci.invalidTag`；失效后计策菜单剔除同盟补给点计策 17（grdFlag.lua `addUnionStrategyBtn`）

## 相关 ETYPE 对照（s1/common/const.lua，全赛季共享）
| 常量 | 值 | 含义 |
|---|---|---|
| ETYPE_FLAG | 87 | 联盟烽火台（眼 + 普通） |
| ETYPE_CITY_FLAG | 105 | 城池领地旗 |
| ETYPE_GATE_FLAG | 106 | 关隘领地旗 |
| ETYPE_NEUTRAL_FLAG | 163 | 中立关隘领地旗 |
| ETYPE_CARDINAL_FLAG | 183 | 战略要地城池大营旗（cardFlag.lua，仅 s5~s10） |
| ETYPE_WATER_CAMP_FLAG | 195 | 水寨旗 |
| ETYPE_WCASTLE_FORCE | 74 | 烽火台守军 |
| ETYPE_SYS_WANDER_FLAG | 219 | 流浪军初始烽火台眼（s9 未使用） |

- 烽火台可挂联盟补给点 / 同盟补给点（计策 Const[18] 烽火台计策 {1,7,10,17}）→ 补给链路见 [project_supply_point](project_supply_point.md)

## 相关会话
- [supply_point_2026-12-07_drag_supply_eid.md](../sessions/supply_point_2026-12-07_drag_supply_eid.md) — 烽火台眼/普通烽火台同类型辨析、失效条件来自此会话
