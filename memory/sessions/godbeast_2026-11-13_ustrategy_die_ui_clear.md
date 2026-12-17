---
project: godbeast
date: 2026-11-13
seasons: s2~s10 通用（神兽系统）；计策使用面板 UseConfirmGB 仅 s5~s10；实测 s9
description: 计策神兽阵亡后主界面计策图标/神兽阁计策显示不清除——根因定位(服务端阵亡未清数据)+方案四轮演进+最终定论(服务端计策终止收口推 c_check_union_strategy，客户端零改动)
related_projects:
  - project_scene_menu
  - project_union
---

# 神兽计策终止 UI 刷新 (s2~s10) - 阵亡后图标/计策神兽显示清除

## 本次任务
计策(USTRATEGY_ADD_GODBEAST=13)给的神兽阵亡后两处 UI 残留：①主界面 Main 包 Main 组件 `ComStateUStratagem` 计策图标(gear=Disp:StateUStratagem) ②神兽阁 CityBossCamp 包 CityBossCamp 组件 `n1683`(gear=Disp:TimeLimit[未通灵,已通灵])。排查根因、方案多轮演进，最终**客户端零改动**收尾。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 加→回退 | s9/module/troop/godBeastControlMgr.lua | 曾在 c_godbeast_op_remove handler 挂"删表前取样 gbType 比对计策神兽→重拉计策效果"，服务端否决该挂点后回退，**最终净改动为 0** |
| 服务端(不在本仓库) | - | ①计策终止收口(阵亡/回收/1h到期)推 c_check_union_strategy ②修复阵亡未清数据 bug(最初阵亡走了普通神兽"回家回血"流程) |

## 关键决策
### 图标清除=服务端推 c_check_union_strategy，客户端零改动
- **选了**: 服务端在计策终止收口推送既有协议 `c_check_union_strategy`；客户端 [MainUp.lua:415-418] 现有 handler 收到即发 `s_req_union_strategy_eff` → c_req_union_strategy_eff 回包 → onUnionStrategyEffChanged → _straList 清空 → StateUStratagem 控制器隐藏图标。全链现成
- **原因**: 接收链零改动；阵亡/回收/1h 三条终止路径在服务端一处收口全覆盖；24h 自然到期客户端有本地倒计时自愈
- **没选**: ①挂 c_godbeast_op_remove 重拉(服务端否决：该协议语义=操控者变更，契约不保证) ②挂实体层 c_notice_reltype/c_del_entity(AOI 范围协议，只发给看得见该实体的客户端，外地盟友收不到，全盟清图标盖不住；base.lua:2521/2352 处理函数第一行查本地实体查不到即跳过) ③挂 c_sync_godbeast_recycle(语义=实体头顶回收读条 UI 同步，state 仅 1回收中/2中止；且只覆盖手动回收一条路，阵亡不推) ④新增专用推送 c_sync_gb_ustrategy_end(一度推荐，服务端权衡后选复用 check)

### 神兽阁 n1683 不做实时刷新
- **选了**: 阵亡时面板开着则保留显示，重进面板拉新
- **原因**: show() 入口(模块级函数，[GodBeastCamp.lua:688])先 reqData 等 OnGodBeastDataChanged 再开面板，重进即最新；产品接受
- **没选**: 阵亡联动 reqData 刷新开着面板（曾实现，后按此决策删除）

### 根因一半在服务端（重要转折）
- 抓包证据: 阵亡瞬间重拉，c_req_all_godbeast_info 回包仍含 strategyTag=true 条目(scnt=0/state=HOME(2)/lastRecoverTime+recycleTime 赋值→服务端把计策神兽走了普通神兽"阵亡回家回血"通用流程)，c_req_union_strategy_eff 仍含 sType=13(leftSec≈24h)
- 两处 UI 是服务端数据的纯投影，服务端数据不清客户端无解。服务端已修复数据+加推送

## 可复用模式
### 计策图标数据链与拉取点穷举（本 session 核心资产）
- 渲染唯一入口: MainUp `onUnionStrategyEffChanged`(MainUp.lua:404) → `setControllerIndex("StateUStratagem", straList+weatherList 均空 and 1 or 0)`
- `s_req_union_strategy_eff` 全部拉取点: MainUp 初始化(477) / **收 c_check_union_strategy 后(415)** / 轮播 timer 本地倒计时≤0(893，24h 制 leftSec) / 点内城等场景按钮(MainUI:2116) / OnUnionCityChanged(unionDataMgr:412) / 放弃关卡(531) / 补给旗实体消失(782) / requestData 进盟重连(1009) / 开计策窗口(StateUStratagemWindow:6) / 神兽阁面板计策倒计时归零(GodBeastCamp:283)
- **结论: 图标是"被动显示、交互才刷"设计**——点图标本身=开 STATE_USTRATAGEM_WINDOW=拉取(查看时消失造成"自动清了"的错觉)；唯一真自动刷新=神兽阁开着且其 1h(existEndTime)倒计时归零。手动回收(面板必关)后图标同样挂着直到下次交互——实测确认回收路径也不推任何协议
### 协议推/拉判定法
- 抓包看 c_ 协议出现前有无紧跟对应 s_ 请求；无请求却收到=服务端主动推。已验证: 阵亡/回收均不主动推 c_check_union_strategy、计策列表、神兽列表
### PANEL_<KEY> 全局名机制
- base/panel/Conf.lua:86-98 `doImportConf` 为面板注册表每项生成 `PANEL_<KEY>` 全局名(lazyImport)，面板文件的**模块级函数**(如 GodBeastCamp 底部 show)经 `PANEL_GOD_BEAST_CAMP.show(...)` 调用。神兽阁三入口: 联盟界面 btnUnionBeast(UnionMy:902,无参)/警戒详情 btnAttriDetail(GodBeastCautionDetail:191,带神兽id)/用完计策确认弹窗(UseConfirmGB:158,带选中神兽id)
### 模块级 show() 先拉后开模式
- GodBeastCamp.show(): WAIT_DATA 防重入 → reqData + simpleHookWithSharedObj 等 OnGodBeastDataChanged(避免旧数据渲染) → createGodBeastScene 建 3D 场景 → 场景加载完 PANEL.create(unpack(params) 透传神兽id)
### GM 测试流程(实测验证)
1. F10→联盟神兽→获得玄武/白虎/麒麟(`add_godbeast 1/2/3`)——前置: 用神兽计策须盟先有≥1只神兽(计策神兽等级=已有最高等级)，否则报"联盟当前尚未拥有神兽，无法使用"
2. F10→联盟相关→联盟计策→输数量(循环 `use_union_strategy <id>`，help 语义"获得联盟计策"=加持卡数)——否则报"计策数量不足"。不需要走策论争锋选卡(change_discuss_buff/fix_discuss_time 是弯路)
3. F10→联盟相关→s5计策→输 13(qcdata:872，id=13 特判直开 USE_CONFIRM_GB)→选未拥有神兽→拖满进度条→`s_use_godbeast_ustrategy(13,gbType,cardIdx)`
- 重复测试: "计策cd时间"输 0.01(单位=时,36秒)+“计策使用上限”输 30(13 号 UseLimit=3/季)
- 打死: 世界选中神兽→GM"选中打白虎/麒麟"(`gb_fight type,x,z,玩家数`，1玩家=3部队，打不死加数多按)——真实服务端战斗
- **红线**: GM"麒麟死亡"/"生成玄武"类按钮是纯客户端伪造(本地直调 for_maker.c_del_entity，qcdata:2705)，服务端不知情，测不了阵亡链路
- 战斗秒杀 `acc_fight_win` 只把当前一场判胜≠杀神兽(血量按场扣)；真秒杀组合=`fight_harm_low 9999999`(设固定伤害)打完 `fight_harm_low` 无参恢复
- 任意 wiz 指令通道: 内服构建按 `` ` ``(BackQuote)开 UTIL_CMD 面板(userDebug.lua:25)，输入即发 s_wiz_command；`help` 列服务端指令表

## 注意事项
- **黑盒协作方假设要逐环列清单验证**: 本次教训——验证了"阵亡推 op_remove"(通知通道)却默认了"阵亡后数据已清"(数据层)，后者恰是根因。对服务端行为应把"推什么/查什么/返回什么"每环都标待验证
- c_godbeast_op_remove 语义=操控者变更(服务端口径)，不可挂"神兽离开世界"业务
- 世界操控列表 c_req_godbeast_op_info 仅管理器初始化全量拉一次，之后纯推送维护(c_godbeast_op_add/remove、c_up_godbeast_state、c_force_hp_change)
- 时间指令只能往前加(ClientCmdDebuger:1035 目标时间<当前直接拒绝)；测试别用 add_time 跳阶段，会把 CD/每日刷新连带搞乱
- 与服务端对齐口径: 推送广播给全盟成员(阵亡触发者可能是敌盟)、三条终止路径全覆盖

## 关联文件
| 角色 | 路径 |
|------|------|
| 神兽阁面板 | s9/panel/godBeast/GodBeastCamp.lua (updateStrategy:268 / show:688) |
| 神兽数据管理器 | s9/panel/godBeast/godBeastDataMgr.lua (GLOBAL_MGR 常驻, _strategyGodId 派生自 strategyTag) |
| 世界操控管理器 | s9/module/troop/godBeastControlMgr.lua |
| 计策图标渲染 | s9/panel/main/MainUp.lua (404 hook / 415 check / 845 轮播) |
| 计策数据 | s9/panel/union/unionDataMgr.lua (c_req_union_strategy_eff:664 / syncStrategyEff:742 / getStrategyLeftTime:758) |
| 计策使用面板 | s9/panel/union/UseConfirmGB.lua (s_use_godbeast_ustrategy:59) |
| 策论争锋(计策获取) | s9/panel/union/UnionDiscuss.lua (s_opt_discuss_buff:489 选卡 / btnUse:497) |
| 世界神兽实体 | s9/module/scene/entity/godBeast/godBeast.lua (dieGradually:1398 / onFlushForce:1429) |
| 实体删除分发 | s9/module/scene/entity/base.lua (doDelEntity:2319 / onDelEntity:2352 / for_maker 注册:2629) |
| GM 工具 | base/module/debug/qcdata.lua (s2联盟神兽页:2278 / 战斗相关:1527 / 联盟计策:864 / s5计策:872 / 策论争锋:4235) |
| 计策配置表 | autocode/Union/s9/UnionStratagem.lua (13 号行:409 "额外获得一个联盟神兽" LastTime=86400/CDTime=24/UseLimit=3) |

## 已知问题（已核实事实）
- 服务端接 check 推送前: 计策终止后主界面图标挂到下次交互才消失（"交互才刷"设计固有，三条终止路径均如此；回收路径因点图标查看而看似自动清除）
- 神兽阁面板开着时计策神兽阵亡: n1683 保留显示，重进面板后消失（产品决策接受）
- MainUp 轮播 timer 在计策列表清空后 handler 跳过停表分支(`if not table.empty(self._straList)`)，旧 timer 最多 5 秒后自愈(轮空→自移除+多发一次重拉)，无害
