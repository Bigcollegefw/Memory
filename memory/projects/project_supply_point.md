---
name: project_supply_point
description: 补给点系统项目经验 (联盟补给点全赛季；同盟补给点 s5~s10)：两种补给点数据源、能当补给点的实体表、拖动 vs 非拖动全部发协议入口及 eid 传递情况、协议/配置/GM
type: project
---

# 补给点 (联盟补给点全赛季；同盟补给点 s5~s10)

## 两种补给点
| | 联盟补给点 | 同盟补给点 |
|---|---|---|
| 来源 | 联盟菜单「设置补给点」：`ORDER_MENU_SET_SUPPLY_FLAG` → `SUPPLY_FLAG_SET` 面板（SupplyPointSet.lua） | 计策 **17「连营通辎」** `USTRATEGY_LEAGUE_SUPFLAG`，走策论争锋卡池（见 [project_godbeast](project_godbeast.md) 的计策通用机制） |
| 客户端数据 | `unionDataMgr._supplyFlagInfo.flagId`（唯一） | `unionDataMgr._strategySupplyEntity[eid]`（可多个，带 leftSec） |
| 统一判定 | `UNION_DATA_MGR.getInst():isSupplyFlag(eid)` 两者都认 | |
| 每日补给次数 | `getTodaySupplyCnt()` | 要地大营独立：`getTodayCardFlagSupplyCnt()`（文案 3.lua:15666） |
| 持续 | 长期 | LastTime 3600（1h），用后有 waitTime=1h 准备期 |
| 设置权 | 本联盟 | 本联盟的目标（`isRelationSelfUnion`），生效后同盟盟友可用 |

## 能当补给点的实体 × 拖动处理（2026-12-07 核实，全部已传 eid）
| 游戏里的落点 | 拖动处理键 | 旗子类型 | 实体脚本 | 赛季 |
|---|---|---|---|---|
| 城池 | `ETYPE_CBFOUND`(112) | CITY_FLAG(105) | npcBuild/cityEntityBuild.lua（关键城 `canSetSupplyFlag()`=false） | 全赛季 |
| 关隘 | `ETYPE_GBFOUND`(114) | GATE_FLAG(106) | gateBuild/gateEntityBuild.lua | 全赛季 |
| 联盟烽火台（烽火台眼 + 普通） | `ETYPE_FLAG`(87) | 自身 | grdFlag.lua | 全赛季 |
| 战略要地城池大营 | `ETYPE_CARDINAL_FLAG`(183) | 自身 | cardFlag.lua | **仅 s5~s10** |
| 水寨攻城大营 | `ETYPE_WATER_ATK_CAMP`(216) | WATER_CAMP_FLAG(195) | waterCamp.lua | 拖动分支仅 s9 |
| 中立关隘 | `ETYPE_NEUTRAL_GATE`(162) | GATE_FLAG | gateBuild/neutralGateEntityBuild.lua | 拖动无补给分支（仅菜单 hook） |

- 城池/关隘：落点是中心实体，拖动处理里用 `getEntityByInfo(gx, gz, tarEntity:getSupplyFlagEType())` 找上面的旗子再 `isSupplyFlag(flag:getEntityId())`
- 烽火台眼辨析见 [project_firebeacon_flag](project_firebeacon_flag.md)；枢要之地=战略要地（代码名/显示名）

## 所有发 s_flag_add_soldier 的入口
| 入口 | 类型 | eid |
|---|---|---|
| 拖动：城池/关隘/烽火台/要地大营（troopDispatch/base.lua `TROOP_DISPATCH_FUNC`） | 拖动 | ✅ 各赛季 5~6 处全传 |
| 拖动：水寨攻城大营（仅 s9） | 拖动 | ✅ `tarEntity:getSupplyFlagId()` |
| 补给旗头顶气泡 → `s_req_flag_soldier_info` → ChooseTroop（grdFlag/cardFlag/s9 waterCamp） | 非拖动 | ✅ `self:getEntityId()` |
| 菜单「前往补给」（entity/base.lua `addGoToSupplyFlagBtn`） | 非拖动 | ✅ `flagId` |
| SupplyPointSet 面板 | 非拖动 | ✅ `self._flagId` |
| 部队列表通用「补兵」TroopList `btnAddSoldier` | 非拖动 | 故意 INVALID_EID |
| 编队页 TroopGroup、部队菜单小补兵 `ORDER_MENU_GOTO_SUPPLY_FLAG_SMALL`（force.lua） | 非拖动 | 故意 INVALID_EID |
| 选兵面板确认时空兵自动补给（ChooseTroop）、拖动落空空兵自动补给（doDispatch） | 自动 | 故意 INVALID_EID |

`tryFlagAddSoldier(eids, flagId)` 语义：flagId 为 nil → 发 INVALID_EID 让服务端默认找，且跳过 `checkSupplyFlagValid`；传了 → 校验失败弹 36820 不发。

## 关键文件
- 拖动派遣：`s*/module/troopDispatch/base.lua`（四张分发表 TROOP/TANK/GOD_BEAST/OTHER_TROOP_DISPATCH_FUNC，`doDispatch`，`handleTouchUpMsg`）
- 补给入口：`s*/module/scene/base.lua` `tryFlagAddSoldier` / `checkSupplyFlagValid`
- 数据：`s*/panel/union/unionDataMgr.lua`（`getStrategySupplyFlagId` 有 TODO「get which one?」，多个同盟补给点取第一个）
- 计策使用：`s*/panel/union/UseConfirmDiscuss.lua`（NeedTarget=TAPT_LIST[17]=7，拖条满→确认→`s_use_union_strategy`）、`UnionMenuTarget.lua`、`UseConfirm.lua`
- 策论争锋：`s*/panel/union/UnionDiscuss.lua`（STAGE_TYPE DRAW_UP/SELECT/PUBLICITY/IN_FOREC，MAX_COUNT=2，`isOpDiscussPermission`）
- 配置：`autocode/Union/sN/UnionStratagem.lua` — Stratagem[17]；Const[16] 城池计策 {2,9,17}、[17] 关隘 {2,9,17}、[18] 烽火台 {1,7,10,17}、[19] 开服第 9 天解锁、[20] 轮次≥3 解锁、[22] 要地大营 {17}

## 协议
- `s_flag_add_soldier(flist, eid)` — 补给（netpconf.lua，common/protocol/force/）
- `s_req_force_supply_flag_src` / `c_req_force_supply_flag_src` — 补给资格检查，info.v==INVALID_EID 需弹确认 36797
- `s_req_flag_soldier_info` / `c_req_flag_soldier_info` — 气泡打开选兵面板前拉补给信息（CONTROL_FLOW_MGR "REQ_FTRANS_INFO"）
- `s_trans_to_flag(fids, flagId)` — 快速运输到补给旗
- `s_use_union_strategy(sType, eid, cardIdx)` / `s_req_union_strategy` / `c_req_union_strategy` / `s_req_union_strategy_eff` / `c_req_union_strategy_eff` / `c_check_union_strategy`
- `s_req_discuss_info` / `c_req_discuss_info` / `s_opt_discuss_buff` / `c_opt_discuss_buff` / `c_call_opt_discuss` / `s_del_discuss_opt` — 策论争锋

## GM 开同盟补给点（内服，qcdata.lua 共享全赛季）
1. F10→联盟相关→联盟计策 输 1（每种计策卡各 1 张，`use_union_strategy 17`）
2. 地图点本联盟城池/关隘/烽火台/要地大营 → 菜单「计策」→ 连营通辎 → 拖条满 → 确认（或 F10→联盟相关→s5计策 输 17 →「选择目标」）
3. 准备 1h 后生效（目标城池开战中跳过）；持续 1h；GM 计策持续时间只改 LastTime
4. 正常流程走策论争锋：F10→策论争锋▼→替换可选计策 17 / 计策时间改明天

## 相关会话
- [supply_point_2026-12-07_drag_supply_eid.md](../sessions/supply_point_2026-12-07_drag_supply_eid.md) — 拖动去同盟补给点走向联盟补给点：5 处 tryFlagAddSoldier 没传 eid，s5~s10 已修提交；测试矩阵；跨赛季三方合并模拟法；烽火台眼/战略要地辨析
