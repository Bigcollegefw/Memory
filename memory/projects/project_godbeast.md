# 神兽系统 GodBeast (s2~s10 通用)

> 神兽=联盟共有的强力单位（玄武/白虎/麒麟，GOD_BEAST_TYPE 1/2/3）。神兽阁(GOD_BEAST_CAMP 面板, CityBossCamp 包)培养/通灵到世界参战/召回回巢回血。联盟计策 13 号(USTRATEGY_ADD_GODBEAST)可额外获得一只**计策神兽**(godBeastInfo.strategyTag=true，仅可通灵一次，召回后计策立即失效，等级=盟内已有神兽最高等级)。

## 核心文件表（以 s9 为例）
| 角色 | 路径 |
|------|------|
| 神兽阁面板 | s9/panel/godBeast/GodBeastCamp.lua（模块级 show():688 是唯一合法打开入口，先 reqData 再开） |
| 子面板 | s9/panel/godBeast/{GodBeastUp,GodBeastRebirth,DonateExp,CityBossChallenge}.lua |
| 计策使用面板(选未拥有神兽拖进度条) | s9/panel/union/UseConfirmGB.lua（仅 s5~s10） |
| 神兽数据管理器 | s9/panel/godBeast/godBeastDataMgr.lua（GLOBAL_MGR 常驻；_godBeastTbl 全量数据；_strategyGodId 派生自 strategyTag） |
| 世界操控管理器 | s9/module/troop/godBeastControlMgr.lua（GLOBAL_MGR；操控列表） |
| 世界神兽实体 | s9/module/scene/entity/godBeast/godBeast.lua（基类）+ xuanwu/baihu/qilin.lua（技能表现子类） |
| 放置预览实体 | s9/module/scene/entity/preBuild/preGodBeast.lua |
| 神兽攻城营地实体 | s9/module/scene/entity/godBeast/cityBossCamp.lua + cityBossLib.lua（攻城动画 playBossAni） |

## 两处关键 UI 的数据源（均为拉取式）
- **神兽阁计策显示 n1683**（CityBossCamp 组件，gear=Disp:TimeLimit）：godBeastDataMgr._godBeastTbl（c_req_all_godbeast_info 回包）.strategyTag → GodBeastCamp.updateStrategy(268) → TimeLimit 控制器(0隐藏/1未通灵/2已通灵，existEndTime>0 即已通灵)
- **主界面计策图标 ComStateUStratagem**（Main 包 Main 组件，gear=Disp:StateUStratagem）：unionDataMgr._strategyList（c_req_union_strategy_eff 回包）→ MainUp._straList(404 hook) → StateUStratagem 控制器
- 拉取点穷举与"交互才刷"结论见 2026-11-13 session（核心资产）

## 协议族
| 分类 | 协议 | 说明 |
|------|------|------|
| 数据 | s_req/c_req_all_godbeast_info | 全量神兽列表(gbType/level/scnt/state/strategyTag/existEndTime/skillInfo)，请求-响应，无推送 |
| 数据 | s_up_godbeast / c_up_godbeast | 升级（回包触发 reqData） |
| 世界操控 | c_req_godbeast_op_info | 仅管理器初始化全量拉一次，之后纯推送维护 |
| 世界操控 | c_godbeast_op_add / c_godbeast_op_remove / c_up_godbeast_state / c_force_hp_change | **op_remove 语义=操控者变更（服务端口径），勿挂"神兽离开世界"业务** |
| 召唤/回收 | s_req_call_godbeast / s_req_recycle_godbeast | 通灵/召回请求 |
| 召唤/回收 | c_sync_godbeast_call / c_sync_godbeast_recycle | 实体读条 UI 同步（recycleInfo.state: 1回收中/2中止），实体层 |
| 实体层 | for_maker.c_flush_godbeast / c_notice_reltype / c_del_entity | 实体同步/死亡表现类型(GRAD→dieGradually)/移除。**AOI 范围协议，全盟级需求不可挂** |
| 计策神兽 | s_use_godbeast_ustrategy(13, gbType, cardIdx) | 计策生效入口，UseConfirmGB 拖满触发 |
| 计策通知 | c_check_union_strategy | **2026-11 定案：服务端在计策终止收口(阵亡/回收/1h到期)推送**，MainUp:415 现有 handler 收到即重拉 s_req_union_strategy_eff |

## 阵亡→计策终止刷新方案（2026-11 定案，客户端零改动）
服务端计策终止收口推 c_check_union_strategy → MainUp 现有 handler 重拉计策列表 → 图标自动隐藏。神兽阁 n1683 靠重进面板拉新（show 先 reqData）。服务端阵亡清数据 bug（曾走普通神兽回家回血流程保留 strategyTag）已修复。

## GM 测试速查（内服实测）
1. F10→联盟神兽→获得神兽（add_godbeast 1/2/3）——用计策前置：盟须先有≥1只神兽
2. F10→联盟相关→联盟计策→输数量（use_union_strategy=加持卡数）——否则"计策数量不足"
3. F10→联盟相关→s5计策→输 13→UseConfirmGB→选未拥有神兽→拖满
- 重测: 计策cd时间 0.01(时) + 计策使用上限 30
- 同一套 GM 开其他需选目标的计策（如同盟补给点 17「连营通辎」）：第 3 步输 17 → USE_CONFIRM_DISCUSS →「选择目标」跳地图 → 拖条；详见 [project_supply_point](project_supply_point.md)
- 打死: 世界选中→GM"选中打白虎/麒麟"(gb_fight)；真秒杀=fight_harm_low 9999999
- 红线: "麒麟死亡"/"生成X"按钮是纯客户端伪造，测不了阵亡链路
- 任意 wiz 指令: `` ` `` 键开 UTIL_CMD 面板；help 列指令表

## 相关会话
- [godbeast_2026-11-13_ustrategy_die_ui_clear.md](../sessions/godbeast_2026-11-13_ustrategy_die_ui_clear.md) — 计策神兽阵亡 UI 残留全案：根因(服务端阵亡未清数据)、方案四轮演进(最终服务端推 c_check 客户端零改动)、计策图标拉取点穷举(交互才刷设计)、GM 流程、协议推拉判定法
