---
project: gvg
description: GVG 跨服公会战客户端框架（战场场景/部队实体/战队协议）——通用经验
created: 2026-10-16
---

# GVG 项目经验 (s1 框架 + s5 联调环境，分支 2026_09_24_gvg)

## 模块结构（镜像 wuchao 分层；s1/module/gvg/ 与 s5/module/gvg/ 各一套，s5 从 s1 复制、联调运行 s5 的）

```
gvgLibrary.lua  GVG_LIB      事件总线(HOOK OnGvgEvent)+单选+getter+进出对局入口
mgr.lua         GVG_MGR      单例 getInst；recordPrevScene/recoverPrevScene；tryEnter/tryExitGameplay
gameplay.lua    GVG_GAME     根节点 gvg_gameplay；entMgr 生命周期；drainPendingList
entMgr.lua      GVG_ENT_MGR  c_flush_gvg_uforce→clsGvgForce:New；camp/tower→建筑实体；pendingList 防加载窗口丢包
scene.lua       GVG_SCENE    客户端类型11；battle_102 地图(3x3)；空地菜单行军/警戒行军；lookAt 可带 notice 发 s_look_at；reloadTouchHandler(GVG_SCENE_TOUCH_HANDLER)
cmdInput.lua    GVG_CMD_INPUT 场景内 wiz 指令输入框（测试环境，独立于 MAIN_UI）
troopDispatch.lua      GVG_TROOP_DISPATCH      部队拖拽状态机（当前单选，接口按列表）
troopDispatchView.lua  GVG_TROOP_DISPATCH_VIEW 拖拽箭头线 + 落点特效(20109)
gvgSceneTouchHandler.lua GVG_SCENE_TOUCH_HANDLER 触摸处理：镜头拖动/双指缩放 + 部队起拖
entity/gvgForce.lua  EGVG_FORCE  ETYPE_GVGFORCE(218)；继承 EBASE_FORCE.clsBaseForce+SCENE_UI_FREEWAR.imlFreeWar
entity/gvgCamp.lua   EGVG_CAMP   大本营(prefab shyt_yingdi)，ETYPE 临时=171  (仅 s5)
entity/gvgTower.lua  EGVG_TOWER  望楼(towerIdx→将台/望楼 prefab)，ETYPE 临时=172  (仅 s5)
debug.lua       GVG_DEBUG    gvg_war 19 对协议调试 + reqLookAt/跟随镜头上报（qcdata gvg▼页）
```

global.lua 注册（GVG_SCENE 必须在 SCENE_MGR 行之前）；尾部按序：GVG_MGR/GVG_GAME/GVG_ENT_MGR/GVG_LIB/GVG_DEBUG(lazy)/GVG_CMD_INPUT/GVG_TROOP_DISPATCH_VIEW/GVG_TROOP_DISPATCH/GVG_SCENE_TOUCH_HANDLER；实体条目 EGVG_FORCE/CAMP/TOWER 在实体区。

## 类型与常量

| 常量 | 值 | 位置 | 备注 |
|---|---|---|---|
| 服务端 SCENE_TYPE.GVG_SCENE | 1014 | s1/common/const.lua | 服务端已同步（双端一致） |
| 客户端 SCENE_TYPE.GVG_SCENE | 11 | base/module/const.lua | 查 SCENE_RES 用 |
| ETYPE_GVGFORCE | 218 | s1/common/const.lua | 客户端补，**服务端同步会冲掉** |
| GVG_WAR_STAGE | PRE=1..ENDING=8 | s1/common/const.lua | 服务端同步，框架未用 |
| GVG_SCENE(GVGX/Z_MAX) | 144/192 | s1/common/const.lua | 服务端同步的格子上限 |

两层类型：切场景链用服务端类型(1014)，场景对象/地图用客户端类型(11)；映射在 funclib CLIENT_TO_SRV_SCENE_TYPE。

## 协议

**战场实体协议**（正式名以服务端导出为准；**已注册在 s5 netpconf**，s5/common/protocol/gvg_war/）：
- c_flush_gvg_uforce(S→C 刷玩家部队，info：entityId/userId/sType/hp/maxhp/attRange/srvx/srvz/degree/relation/heroInfoList[负posId三将]/standIdx/matchEff/rangeEff[字符串]；**无 userName/groupId**)
- c_flush_gvg_war_camp(S→C 大本营 {entityId,x,z}) / c_flush_gvg_war_tower(S→C 望楼 {entityId,x,z,towerIdx,occGroupId})，另有 srv_gate/c_gate_enter_gvg
- s_gvg_fmove(flist,gx,gz) / s_gvg_caution_move(flist,gx,gz) / s_gvg_fattf(flist,eid)（命名沿用 wuchao 改名，导出状态未单独验证）
- 表现复用通用协议：c_rts_troop_pos(插值移动)/c_force_att_act/c_force_hp_change/c_del_entity
- s_look_at(posList{minx,minz,maxx,maxz}chunk矩形, needEndTag) 视野上报/AOI 协商（common/protocol/entity/，全赛季通用）：进场 lookAt(...,true) 自动一发；跟随上报走 GVG_DEBUG 开关；节流 baseScene delayReqLookAt 1s

**gvg_war 战队 19 对**（已导出，GVG_DEBUG 全覆盖调试）：
- 查询：req_stage(stage+startTime/endTime/baseTime)/req_base/req_list/req_team(teamId)/req_memlist(teamId)/req_apply(page)/req_invite(page)
- 操作(回 state 码)：create(name)/dismiss/quit/rename(name)/invite(uid)/kick(uid)/transfer(uid)/set_starter(uidList)/apply(teamId)/reply_apply(uid,accept)/reply_invite(teamId,accept)
- 推送：sync_team(战队+成员全量)/invite_changed(变化信号)
- tbl：gvg_team_info/gvg_member_info(含 starter)/gvg_apply_info/gvg_invite_info

## 事件总线

GVG_LIB.EVENT 枚举 + broadcastEvent = HOOK.doHook(HOOK.HookType.OnGvgEvent,...)。HookType 在 base/module/hook/normalHook.lua 追加 "OnGvgEvent"。实体/管理器用 registerHookEvent(OnGvgEvent) 订阅，释放自动解绑。

## 关键调用链

- 进场景：qcdata按钮→GVG_LIB.tryEnterGameplay→GVG_MGR:tryEnterGameplay(先建 gameplay 注册 flush 监听)→SCENE_MGR.enterGvgScene→switchToScene(1014,无notReq)→DATA_CENTER.reqSwitchScene(先 SERVER_TIME.syncServerTime 发 s_req_srv_time，再 imptReq 发 s_switch_scene)→c_switch_scene 回包→doSwitch→SCENE_FACTORY[1014]→GVG_SCENE.clsScene:New→SCENE_RES[11] 加载 instance_109→回调 gameplay:start
- 出场景：tryExitGameplay→recoverPrevScene(genReconnectData 恢复)→closeCurScene(1014) 调 GVG_LIB.tryExitGameplay({noSwitch=true})+GVG_SCENE.closeScene
- 部队指令（点选）：点己方部队 GVG_LIB.trySelectTroop→点空地菜单→scene:tryMoveForce→for_caller.s_gvg_fmove({选中fid},gx,gz)；点敌方菜单→s_gvg_fattf
- 部队指令（拖拽）：按住己方部队拖动 → GVG_TROOP_DISPATCH → 松手空地 `tryMoveForce`(s_gvg_fmove) / 敌方 `s_gvg_fattf`；拖拽本身纯客户端无协议（详见 session gvg_2026-10-21）

## 场景交互（指令框 / 拖拽）

**wiz 指令输入框 GVG_CMD_INPUT（s5/module/gvg/cmdInput.lua）**
- MAIN_UI 进 GVG 被 `PANEL.trySetVisible("MAIN_UI", false)` 整体隐藏，主界面左下 `groupWizard` 一起没了，故独立动态创建
- 纯 Lua 建 UI（不改 FGUI 包）：`UI_COMPONENT.clsGComponent` 容器 + `FGUI_NODE_BASE.createGraph` 背景 + `UI_INPUT_TEXT.clsGTextInput` + `FGUI_HELPER.createObject("Common","Button_Special1_blue")`，挂 `LAYER_TOP_QC_TEST` 左下
- 门禁 `GAME_CONFIG.SHOW_TEST_BTN or FUNCLIB.isTestEnv()`；场景 `__init__` show / `release` hide
- API：`show()/hide()/isShown()/setText(txt)`；空输入（含纯空格）点「指令」或回车 → `PANEL.tryCreate(nil,"GM_TOOLS")`；非空 → `USER_DEBUG.tryDoCdmWizard` → `s_wiz_command`
- GMTools 指令集行点击：优先 `GVG_CMD_INPUT.setText(cmd.cmd)`，返回 false 再回退主界面 `MAIN_UI:setCmdInputTxt`
- **释放铁律**：`release()` 内部走基类 `removeRootUd()` → fguiNode 版已 `dispose()` 并置空 `_rootUd`；再手动 `dispose()` 会 `attempt to index field '_rootUd'` 崩

**部队拖拽 GVG_TROOP_DISPATCH（单选，接口按列表）**
- 三件套：`gvgSceneTouchHandler.lua`（触摸/镜头/缩放）+ `troopDispatch.lua`（状态机）+ `troopDispatchView.lua`（箭头线/落点）
- 起拖：触摸按下命中任意己方部队（先 `isFightIconClickOn` 再 `isClickOn`）且非单点行军模式；屏幕位移 > 50px 才建拖拽线
- 松手：起点格==终点格→当点击；敌方部队→`s_gvg_fattf(eids,tarEid)`；空地→障碍(land/water)不下发，否则 `scene:tryMoveForce(srvx,srvz,eids)`；友军→按空地
- 落点表现：箭头线终点吸附目标实体，落点用 `DATA_EFFECT 20109` 特效（大地图/乌巢同款）；`highlight.prefab` 的 `createGrids()` 在三处 view 里都是死代码（无调用点）
- `collectSelectedTroops`（场景基类通用接口，单点行军模式用）约定返回 **fid 数组**

## 战队数据层 gvgDataMgr（2026-11-02 已抽取，触发信号①成真）

**形态**：`s1/panel/gvg/gvgDataMgr.lua` → 全局 `GVG_DATA`（global.lua 注册在 GVG_LIB 行后，非 lazy；**放 panel 目录照 Act1105 DataMgr 先例——module/gvg/ 是局内战场框架不放 UI 数据层**）。clsObject 单例 getInst()（照 GVG_MGR 模式）；`__init__` 内即 initNetEvent（监听先于任何 req 发出，无丢包窗口）；单例常驻不释放=协议监听永久有效。命名不带 team——stage 等非战队数据也在其中，将来别的页面数据共用。

**职责**：`_stageInfo/_teamInfo/_memberList/_divName/_teamRank` 缓存 + 协议监听（req_stage/req_base/req_memlist/sync_team/req_division_info/req_team_rank）+ TEAM_CHANGE_PTOS 回执兜底**（2026-11-04 s5 分层改造：队伍层 create/dismiss/rename/set_announce/sign_up/invite/quit/apply→只拉 base；人员层 set_starter/kick/transfer/reply_apply/reply_invite→base+memlist；**仅 s5 已改，s1 仍是旧版全量拉，验证后同步**）** + getter/isLeader。**reqAll 分两层（2026-11-04）**：`reqBaseData()`（阶段+本队，登录/MainUI 用）+ `reqAll()`（基础+分区名/排名等页面级数据，GVG 面板打开用）——页面级数据不进登录请求。⚠️**s5 有整套 GVG UI 复制件**（s5/panel/gvg/，联调跑 s5），gvgDataMgr/MainUI 等改动要双端同步，s5 版本多了 getLeagueSeason/getDivisionList 等联赛配置方法（DATA_GVG_MOD）。

**变更广播**：`GVG_LIB.EVENT.OnGvgDataChanged`（gvgLibrary EVENT 枚举追加）→ broadcastEvent 走 OnGvgEvent 总线；GVGTeamHome registerHookEvent(OnGvgEvent) 过滤后转发自家 onDataChanged → 子面板。

**2026-11-24 用户重构后现行架构（覆盖上文部分旧描述）**：①TEAM_LEVEL+MEMBER_LEVEL 两表合并为 **TEAM_CHANGE_PTOS**（15 协议，state==1 只拉 base）；②**_memberList 从 DataMgr 删除、下沉 GVGTeamPage 自持**（InitFunc 监听 c_gvg_req_memlist + reqMemberList() + MEMBER_CHANGE_PTOS={reply_apply,reply_invite} 重拉），TeamHome.getMemberList 转发 teamPage；③getInst 改走 `GLOBAL_MGR.getMgr(GLOBAL_MGR.TYPE.GVG_DATA)`；④reqAll→reqStageDerivedData(stage) 按阶段拉衍生数据（DIV_ANN 起 division_info、SCORE_ROUND~FINAL_ROUND 且有队才拉 match_info(无队服务端报错)+my_force；赛程 / 积分榜 / 结算数据由各页面自持懒加载，见下方「局外赛程页数据流、赛区与积分榜」节）。**⚠️同一 handler 重复注册协议会被拒（第二个失效）**：独立监听与协议表循环撞名时合并到一处。**局外 UI 状态机/独立页/转让弹窗全套经验见 session gvg_2026-11-24_lobby_ui_full**。

## 局外 UI 关键坑（2026-11 沉淀）

1. **SERVER_TIME 是快照推算**：getCurrServerTime=对时快照+本地钟，只登录/切场景/部分 GM 操作对时——GM 改服务器时间后客户端永远追不上 startTime（倒计时/入场门槛全错）。修法：GVGTeamHome 开面板 syncServerTime + onServerTimeChanged 钩子重刷
2. **入场链不能裸发协议**：btnEnterBattle 必须 GVG_LIB.tryEnterGameplay()（单例未创建时 c_gvg_enter 无监听者，回包静默丢弃）；closeLobbyPanels 需含 GVG_TEAM_HOME 否则局外面板叠在局内 UI 上
3. **getBtnConf 嵌套按钮必须 widgetPath**：看层级导出缩进归属，子组件内按钮不写路径=静默绑不上（btnViewDivision 案）
4. **isSignUp 报名截止后不可靠**：阶段分支(stage≥MATCH/DIV_ANN)不得 AND signed，队伍存在=已进本届
5. **UI 更版三步**：重导 fgui_hierarchy→diff 行模板→重读代码再 Edit；"显示文案不对"先查运行时加载源（guiTemplate 散文件/assets res bundle/打包体 game_Data 可能是三个不同版本）
6. **赛区名两跳**：协议 divId=Division 表主键→Name 字段才是语言 id→getStringById；match_info.status 复用 GVG_SCHEDULE_STATUS（BYE=4 区分"待匹配/轮空"——两者都 oppTeam=nil）

**基类用 `GLOBAL_MGR.clsMgrBase`**（照 Act1105DataMgr，自带 registerNetEvent/registerHookEvent/timer，`_name` 要设）。⚠️教训：clsObject 基类**不带** registerNetEvent（module/gvg 战场框架的 entMgr 是自己手写包装的）——初版照战场惯例继承 clsObject 手写了 EVENT_HANDLER 包装，用户指出 Act1105DataMgr 直接用后换基类删掉包装。**UI 侧数据层选 clsMgrBase，module/gvg 战场框架选 clsObject+手写**，两套别混。

**触发原因**：聊天邀请卡片点击需要"我是否已有队"，原 GVGTeamHome 面板缓存生命周期外摸不到（chatLibrary 渲染器消费）。

**面板关系**：GVGTeamHome getter 全部转发 DataMgr（子面板 `getMainPanel():getXxx()` 接口不变零改动）；GVGTeamInfo 弹窗自持 `_teamInfo`（create 参数传入）与数据层无关勿混淆；`_allList/_showList/_showMembers/_showMain/_showSub` 等页面私有视图缓存永不进数据层。

**登录拉取/换号重置（2026-11-02 全项目 survey 后定案）**：`MainUI.lua` InitFunc 加 `GVG_DATA.getInst():reqAll()`（插在 CHAMPION_AUCTION reqData 后）。survey 结论：①主流=TROOP/BANDIT/UNION_AUCTION/CHAMPION_AUCTION 等——常驻单例**不做登出重置**，靠 MainUI InitFunc 登录统一重拉 + 数据"整包覆盖"形状（登录重拉=事实重置，autoSelectSever 切号场景也覆盖）；②Act1105 的 userId 快照 checkUserSwitch 是独一份（被本地存档逼出来的，无存档别学）；③UnionAchi 随宿主面板 release（数据只服务本面板族才用，会杀掉跨面板缓存优势）；④OnUserLogin/OnLogout 钩子重置**全项目零先例，别用**。GVG 三表均整包覆盖形状→走主流①。副作用顺带解决懒实例化窗口（登录即挂监听，sync_team/invite_changed 不再丢）。

## 坑与解法

1. **s1/common/const.lua 服务端同步冲掉客户端条目**：ETYPE_GVGFORCE/NO_SAVE_SCENE 客户端补了会被冲（已发生多次）。项目决定等服务端在其 const 中维护这些条目，客户端不重补；条目缺失期间 GVG 部队实体创建不可用（战队协议调试不受影响）
2. **cameraHandler ROT_CONF 无兜底**：新场景缺条目，getScaleInfo 解引用 nil 即崩——必加
3. **baseWorldScene addEntity 抽象(assert false)**：子场景必须实现 addEntity（tryRemoveEntity 基类有实现）
4. **切场景 0.1s 加载窗口**（SCENE_SWITCH_LOAD 后 callOnce(0.1) 才 createScene）：推送型协议数据会丢，用 entMgr pendingList+drain 模式；拉模式(wuchao s_req)无此问题
5. **global.lua 注册顺序**：进 SCENE_FACTORY 字面量的场景模块必须在 SCENE_MGR 之前注册（lazy 代理）
6. **服务端未实现 1014 时表现**：s_switch_scene 发出后断连踢线（非超时路径）；正确拒绝应回 c_switch_scene(0)。后续服务端已打通 1014 切场景（2026-10-20 联调状态）
7. **registerNetEvent 协议名末尾空格**：监听静默失效不报错（s5 entMgr 实例），复制协议名字符串后核对首尾
8. **地图与边界**：战场图已换 `battle_102`（3x3 区域 = 144x192 格），边界为 `minx=0/minz=0/maxx=249415/maxz=288000`（与 lynbScene 的 level_101 一致）；旧乌巢边界 71400/87800/178000/207300 会把服务端坐标为 224300,229500 的实体剔掉。边界只影响 `calLookAt` 镜头钳制和初始镜头中心。qcinit 的 ____Maker 打印只证明 netpconf 解出，不证明业务监听挂上
9. **sType 非法值崩客户端**：getSoldierKindByType 内 sInfo.Kind 无 nil 保护，sType 必须是 autocode/Soldier.lua 合法 id
10. **建筑实体接入模板**：entMgr 监听→x/z 适配 srvx/srvz→EBASE.clsBase:Inherit→doAsyncTask→showModel（PREFAB_POOL.fetchAsync+isValid 判+updateColliderBox）；模板 s5/module/scene/entity/activity/act1065/{mpwCamp,mpwTower}.lua，prefab：大本营 shyt_yingdi/望楼 shyt_wanglou/将台 shyt_jiangtai

## 新场景接入 checklist

见 session gvg_2026-10-16_s1_framework.md「可复用模式」节（12 步完整清单 + MYSTIC_DOOR 反向核对法）

## 局外部曲交换 UI（仅 s5；2026-12-02 沉淀）

**页面**：交换页 `GVG_PREPARATION`（GVGPreparation.lua / GVGPreparationContent：左栏 comControl「我操控的」+ 右栏 comDeposit「我交换出去的」+ 选曲浮层 comChooseTroops）、获取池 `GVG_COMMISSION_POOL`（GVGCommissionPool.lua）、部曲详情弹窗 `GVG_TROOPS_DETAIL`（GVGTroopsDetail.lua，PANEL_WINDOW）。入口是 GVGHomePage 的 btnCommission。

**数据模型**：四个列表共用 tbl `gvg_lobby_force_info{forceId, fidx, ownerId=原主, agentId=使用者("-1"=无), isTrusted=已放入交换池, soldierType, heroList[{heroType,pos,heroCard}]}`。`my_force` **含**已交换出去的队；`my_agent_force` 我操控的；`my_trust_force` 我交换出去的；`req_force` 池全量。`reqExchangeData()` 四个一起拉（打开交换页、四种交换操作成功后）。详情走 `s/c_gvg_req_force_detail(forceId → {forceId, speed, attRange, heroInfoList[fhero_sim_info]})`；`req_force_sim_info` 是局内接口（传实体 id），不要当局外详情用。更换兵种 `s/c_gvg_switch_force_soldier(forceId, soldierType[, state])`，成功只重拉 my_agent_force。

**口径**：可获取操控次数 = Const[5] − my_force 里未交换的队数 − 我操控的队数；满兵 = 武将数 × Const[18]；部曲名 = 33371「%s队」（无武将用 DEFAULT_TROOP_NAME 按队号取）；队主名、操控人名、头像走 GAMEPLAY_CACHE_LIB。

**面板原则**（用户定案）：入口只在局外，所以不做入场锁定、不做结束态；不在 gvgDataMgr 里用 memlist；行列表保持服务端顺序，选曲浮层按 fidx 升序；协议回执优先重拉受影响的那个列表，不改数据层缓存。

**FGUI 读法**：控制器页 id ≠ 下标（删页会留空洞，setControllerIndex 用下标、齿轮 pages 用 id）；层级导出里的 `Disp2:` 是第二关联控制器 gearDisplay2（和主显隐条件 AND/OR）；**2026-12-03 起导出器直接列出它的可见页**（`Disp2:c[页…]`=与 Disp 取且、`Disp2:c||[页…]`=取或、`[*]`=全部页），此前要去策划工程 XML 读；Look 齿轮 values 是「透明度,旋转,置灰,可触摸」；Check 按钮的 Lua 回调里 isSelected() 已是点击后的值。细节见 session gvg_2026-12-02_commission_exchange_ui。

## 局外战队页成员体系（仅 s5；2026-12-09 沉淀）

**宿主**：`GVGTeamPage`（GVGTeamContent，view[加入战队,战队资料,调整首发]）。成员行 MemberRow 被资料页 listMembers 和管理页 listMain/listSub 共用，统一走 `renderMemberRow(info, item, layout)`。

**成员行控制器**：`actionState`[详情,无操作,选中]（1 只用于已入场 isEntered；2 只用于菜单打开时被选中的行）、`c1`[队长,副队长,成员]（身份角标）、`isSelf`、`HasBegin`、`GvGinside`、`onlineState`、`layout`。

**身份**：队长=`userId == teamInfo.leaderUId`，副队长=`isVice`；`GVG_DATA.getMemberRole(info)` 返回 0/1/2，直接当 `c1` 的页索引。副队长权限同队长（资料页 state 和首页摘要都走队长状态）；仅队长能任命/撤销副队长、移交队长、解散。资料页另有 `identity`[队长,非队长]：队长设 0，其他人都设 1。

**成员菜单 GVGMemberMenu**：`permission` 8 页（仅查看 / 副队长未报名·已报名管理 / 队长未报名·已报名的任命·撤销 / 副队长本人辞职），页在 `calcMenuPermission` 里算。踢人条件=未报名且阶段 < MATCH；已入场成员点按钮无反应。移交队长的目标若是副队长，先 `s_gvg_set_vice(uid,false)`，撤销回包成功后再 `s_gvg_transfer(uid)`。

**三个确认弹窗**：`GVG_CAPTAIN_SELECT`（移交，回调写法，协议由战队页发）、`GVG_DISMISS_TEAM`（解散，自己发协议）、`GVG_CANCEL_REGISTER`（取消报名，带「提交中」态，战队页和首页摘要共用）。文案都由 UI 配，Lua 不设。

**推送刷新**：`c_gvg_sync_team`（服务端推给成员的战队+成员全量）在 s5 当作变更信号——战队页重拉 memlist、数据层重拉 base，不直接拿推送数据改缓存。

**排序**：默认 队长→副队长→成员→原顺序；表头三态（未筛选/降序/升序）；次级键 `rank = 角色*100000 + 原下标`；管理页固定战力降序。

**浮层定位**：`rowItem:transformPoint(0,0,com)` 取行的实际位置（`getXY` 是列表内容坐标，滚动时不变）；横向锚在 `btnAction` 左侧 22px；纵向夹到面板内；菜单高度取 `imgMenuBg:getHeight()`（Size 齿轮随 permission 页变，菜单组件自身高度固定 182）。

**坑**：①比较函数里的 `a and b or c` 陷阱会让比较自相矛盾，`table.sort` 越界把 nil 传进来（本引擎不报 invalid order function）；②`PANEL.create` 的参数按位置传给 `InitFunc`，多传一个会整体错位；③列表重绘前先关菜单（虚拟列表会复用行）。细节见 session gvg_2026-12-09_team_member_menu_vice。

## 局外赛程页数据流、赛区与积分榜（仅 s5；2026-11-16~24 接入，2026-12-17 按现行代码核对）

**赛程协议（`s5/common/protocol/gvg_war/`）**：
- `s_gvg_req_my_schedule(divId)` → `c_gvg_req_my_schedule(divId, matchList[])`：我方战队全轮次
- `s_gvg_req_score_schedule(divId, round)` → `c(divId, curRound, matchList[])`：积分赛赛区赛程，按轮查询，`round=0` 表示当前轮
- `s_gvg_req_final_schedule(divId)` → `c(divId, curRound, matchList[])`：淘汰赛全量
- 条目 `gvg_schedule_info{round, bracketType, startTime, team1, team2, score1, score2, status, winnerId}`，`status` 取值 = `GVG_SCHEDULE_STATUS`

**缓存与请求都在页面**（`GVGSchedulePage`；gvgDataMgr 不持有赛程数据）：`InitFunc` 里 `initScheduleNetEvents()` 自注册三个回包监听；`_scheduleMap[divId]`（淘汰赛）/ `_myScheduleMap[divId]` / `_scoreScheduleMap[divId] = {curRound, rounds[round]}`（按条目 round 分桶，回包涉及的轮整体覆盖）。回包 `divId <= 0` 不缓存。按需请求 `reqXxxIfNeeded → reqDataIfNeeded(reqKey, hasCache, doReq)`：有缓存或在途则跳过；在途表 `_pendingReqs` **只置位不清**，靠缓存命中挡重复（某次请求无回包时，该 key 在本次面板生命周期内不再发，重开面板才重拉）。

**懒加载守卫**：SUB_PANEL 在主面板 `createSubPanel` 时就全部创建并执行 `InitFunc`（`SUB_PANEL.create` 直接 `conf.cls:New`），不是切到该页才建。`ensureScheduleData` 开头 `if not self._pageOpened then return end`，`onSwitchPage` 才置 true。按阶段：淘汰赛只拉 `final_schedule(当前淘汰赛赛区)`；积分赛拉 `my_schedule`（仅入队）+ `score_schedule(scope 赛区, 0 当前轮 + 选中轮)`。

**当前轮**：`score_schedule` 回包 `curRound` 优先，回退本地 `calcCurRound`（FIGHT 轮 > 已开赛最大轮 > 1）；首次拿到赛程把轮次页签定位到当前轮（`_roundLocated`）。积分赛轮数读配置 `DATA_GVG_MOD.getMatchIntervalList(season, SCORE_ROUND)` 的条数（`getPointsRoundCnt`，缺省 8）。

**赛区两个 getter**（gvgDataMgr）：`getDivisionId()` = 真实分区（未入队 / 未分区时 `division_info` 回 **0**）；`getDisplayDivId()` = 展示用（`> 0` 用本队赛区，否则 Division 表第一个）。赛程、结算公示、积分榜弹窗的默认赛区都用后者。⚠️Lua 里 `0 or 1` 仍是 0、`if not divId` 拦不住 0，赛区兜底要显式写 `divId > 0`。未参赛玩家在赛程页默认落到「一赛区总览」（`_scopeAdjusted`）。

**赛区数量** = Division 配表行数（`getDivisionList()`，`GVG_CN_1.lua` 的 Division sheet），与协议无关。`areaCount`[两赛区,三赛区] 控制器在 `GVGScheduleContent` 里有多份（根级 + `comPoints` + `comReward`），FGUI 齿轮只认祖先链上的控制器；`refreshAreaCount` 同时设根级与 `comPoints` 两份。

**淘汰赛赛区切换（现行）**：根级下拉 `comboArea`（`UI_FUNCLIB.initCombox(self, {"comboArea"}, cbConf)`，`touchFunc = "onKoAreaChanged"`，仅淘汰赛阶段可见）。`_koDivIdx` 是当前赛区下标，分区回包后一次性定位本队赛区（`_koAreaAdjusted`），`getKoDivId()` 供 `refreshKnockout` / `ensureScheduleData` 使用。根级 `areaScope`[一赛区,二赛区,三赛区] 控制器被代码设置，但现行层级导出里没有节点挂它的齿轮。

**积分榜**：`s_gvg_req_score_rank(divId)` → `c(divId, updateTime, rankList[])`，条目 `gvg_score_rank_info{rank, teamId, name, flagId, power, score}`。
- 弹窗 `GVG_SCORE_RANK`（`GVGScoreRank.lua`，赛程页 `btnOpenRank` 打开）页面自持 `_rankMap[divId]`（`initRankNetEvents` / `reqRankIfNeeded` / `ensureRankData`）；赛区页签两套列表 `listAreas`（三赛区）/ `listTwoAreas`（两赛区）；底部 `comSelfRank` 本队行（`selfRankState`[未加入战队,本队有排名,本队暂无排名]）；`txtUpdatedAt` ← `updateTime`；晋级名额读 `getLeagueConst(7)`
- 战队资料页「排名」：`GVGTeamPage:ensureScoreRank()` 自拉本队赛区，`getMyTeamRank()` 在榜里查本队 teamId
- gvgDataMgr 不缓存积分榜

**数据广播 ≠ 刷新触发器**：`GVG_LIB.EVENT.OnGvgDataChanged` 由任何 GVG 数据回包广播，`GVGTeamHome:onDataChanged` 转发给所有子面板。子面板在 `onDataChanged` 里"清缓存 + 重拉"会被无关回包反复触发——`GVGTeamPage` 战队列表不在 `onDataChanged` 里无条件重拉，用 `_hadTeam` 边沿（有队→无队才失效重拉）+ `onSwitchPage` 无队每次进页拉最新；在途防抖表同理不在 `onDataChanged` 里清空。

**运行时报错两条**：① 没调过 `virtualize` 的 GList 调 `refreshVirtualList()` → C# 抛 `FairyGUI: not virtual list`；② `GComponent:setControllerIndex` 是 `getController(name).selectedIndex = index`，无 nil 保护，控制器被 UI 删除后仍调用会 index nil。

**首页入场到点刷新**：`GVGHomePage:refreshStartTimer` 用子面板基类定时器——先 `self:removeTimer(self._startTimer)`，再 `self._startTimer = self:createOnceTimer(fn, leftTime + 1)`，到点 `s_gvg_req_match_info()` + `onDataChanged()`；子面板 `release` 时基类自动释放 `_timerHandler`。

细节见 session gvg_2026-11-24_schedule_page_integration。

## 局外赛程页 GVGSchedulePage（仅 s5；2026-12-14 沉淀）

**协议与空结构体**：`c_gvg_req_score_schedule` / `c_gvg_req_my_schedule` / `c_gvg_req_final_schedule` 中的 `team1/team2` 为嵌套 struct `gvg_team_info`，未匹配对局反序列化后是空表（`teamId=""`, `flagId=0`, `status=0 (NONE)`）而非 `nil`——判空必须用 `getValidTeam(team)`（`team and team.teamId and team.teamId ~= ""`），不可直接 `if team1`。**`my_schedule` 的轮空记录（`status=4`）两队也都是空结构体、不带本队 teamId**，所以 `buildOwnRoundMap` 不能只靠 teamId 识别本队：两队都无效的占位记录也要纳入，再按 `status` 区分 `BYE`（轮空）/ `NONE`（待匹配）。

**淘汰赛对阵顺序**：同轮各场 `startTime` 全相同，Lua 5.1 `table.sort` 是不稳定快排（4 条同值实测排成 `[1,3,2,4]`），不能用排序决定卡片槽位；`buildKnockoutData` 已改为 `table.insert` 严格保持服务端下发顺序，对阵连线与配对正确性由服务端数据负责。

**双败 14 场结构**：`WINNER(1)` r1(4 场)→r2(2 场)→r3(1 场=四强 `wFinal`)；`LOSER(2)` r2(2 场)→r3(2 场)→r4(1 场=四强 `lSemi`)→r5(季军赛)；`FINAL(3)` r6(总决赛)。胜者组 `comFinal` 与败者组 `comTeam0` 均表示晋级四强的 2 个名额，统一走 `renderQuadCard`（固定 `state=5` 已晋级、`result=0`），`round=3` 胜负在四强决赛页 `comFinals0` 展示。

**`GVGBracketMatchCard` 控制器**：`state`[0待匹配,1待开战,2进行中,3已结束,4轮空,5已晋级]；`slotState`[0双方已定,1上方待定,2下方待定,3双方未定(pageId=`6`)]。`state==1` 时由 Lua 写入 `LANGUAGE.getStringById(11719) .. " " .. os.date("%m.%d %H:%M", startTime)`；双队名槽由 Lua 无条件写队名或 `LANGUAGE.getStringById(2687)`（“虚位以待”）。

**坑**：①**FGUI 编辑器正常但游戏里显示错图/错字**——多语言自动标注工具在 `customData` 填的 `gearIcon`/`gearText` 第 3 段默认项会在运行时被 `fguiHelper.lua` `SetDefaultValue` 覆盖掉 XML 原生的 `default=""`（编辑器不解析 `customData`），需隐藏的节点必须挂 `gearDisplay`（`GVGAreaMatchRow` `n2/n3` 案）；②虚拟列表 `listOwnRounds` 中无 `gearDisplay` 的 `txtOpponentPower` 在 `not oppTeam` 分支必须 `setText("")`，否则滑动复用会残留旧行战力。细节见 session gvg_2026-12-14_schedule_page_fixes。

## 局外编队页 GVGFormation（仅 s5；2026-12-15 沉淀）

**UI**：`GVG_FORMATION`（Conf.lua:1246，packName GVGLeagueTeam / comName **SetTroopsNew**，id rxsdtdbu8l）是乌巢 `Act1013/SetTroopsNew`(rdyq7y) 的逐节点拷贝，交互层照 `WuChaoTroopEdit.lua` 1:1。24 个依赖资源 id `a1300001~a1300024`（`SetTroop/` 下 ComHeroCard/ComDeployHero/ComDeployHeroCard/ComDeployHeroList/ComAttributeTroops(1)、`Button/` 下 ButtonSoldier→Component/ButtonSoldier 等）。旧组件 `GVGLeagueFormation`(e2100b) 已无代码引用但仍在包内。入口：GVGHomePage / GVGTeamPage（无参）、GVGPreparation.lua:448（`{tpos = fidx}` 定位页签）。

**结构速查**：根控制器 `SoldierState / OpenDeployHero / NoHero / OpenBuffDetail / ChangeSoldier / SoldierBattleImage / HeroFilterContions / attribute`，过渡 `in / listin / open`。槽位卡 `comHeroCard1~3`（ComHeroCard 190x300，控制器 `CardStage[TroopOut,未上阵,未解锁] / TroopOut / HighLight / Slot / isPVP / Grade / Move / isAdapt`，子 `comHeroCard`(Common/Card_l) `btnCancel` `btnDetail`）。选将浮层 `comDeployHero`（`RemoveHero` 控制器，`comHeroList.listCard` → item ComDeployHeroCard：`comCard / rangeTouch / btnDetail`）。其它：`n695`=ButtonSoldier、`filterState`=ButtonScreen、`btnSetAll` 一键同步、`n597` 浮层关闭、`rangeMaskDeployHero` / `rangeFilterClose1` 蒙版、`graphOnTroopEff` 上阵特效挂点、`btnZhenYing.graphEff` 阵营特效、`imgSoldier` 3D 兵种模型 loader。专精面板：`listChaengeSoldier`（item Common/ComChangeSoliderCard，`lock` 6 态 / `select`）、三系 tab `btnFoot/btnArrow/btnRider`（ButtonSpSoldier）、描述 `n729`（ComSpSkill，`n5` → ComText）、保存 `btnEditChangeSoldier`、关闭 `btnClose`。

**数据与协议**：只吃 `c_gvg_req_my_force(forceList, locked)` → `GVG_DATA.getInst():getMyForceList() / isMyForceLocked()`。单队 `{fidx, soldierType, heroList[{heroType,pos,heroCard}], ownerId, agentId, isTrusted}` 转 `{heroTbl={主将/副将位→heroType}, sCategory}`。保存 `s_gvg_save_force({ {fidx, heroList={{k=heroType,v=fpos}}, soldierType} })` 单队整发；撤掉主将 → `s_dismiss_gvg_force({tpos})`；一键同步 `s_sync_gvg_force()`。三者的回执都被 gvgDataMgr 收进 `FORCE_SELF_PTOS` 自动重拉 my_force → `OnGvgDataChanged` → 页面 `updatePanel()`。

**口径**：页签固定 5（Const[5]）；兵力 = 上阵将数 × Const[18]=8000；兵种等级满级；属性 flags 与乌巢相同（`useSoldierMaxLvAdd / techUseMaxLv / troopBaseSCnt=0 / noCityAdd / noDressBuff / noAffair`）；锁定态 `vertifyEditMode() = not isMyForceLocked()`；卡片 Location 用 index 14「跨服联赛」（策划在 Common/Card_l 末尾加的态，页 id 66），`txtTroop` = 35305「%s部曲」(主将名)，顶部 `txtName` = 33371「%s队」。

**视图模型**：proxy 是 GVGFormation.lua 内的 local class，接口对齐乌巢 `WUCHAO_TEDIT_PROXY`（TROOP_BUFF 弹窗依赖 `getAttrInfoTbl / getHeroType / getPos / getName / getIsWuChaoProxy`，后者返回 true）。属性账本与乌巢快照的通用原理见 project_troop_attr。

**与乌巢的差异**：兵种切换是主编队式专精面板而非三系箭头循环；无营地槽位锁/解锁跳转；武将数据读玩家真实数据（乌巢是服务端 50 级快照）；`isTrusted` 队在编队页不做只读拦截（用户定案，trust/agent 列表归交换页）。

细节见 session gvg_2026-12-15_formation_settroopsnew。

## PANEL_WINDOW 弹窗"点外关闭"机制（base 层，全赛季通用；2026-12-16 沉淀）

弹窗点外关闭是**两层**（`base/module/fairyGUI/panel/windowPanel.lua`）：①基类 `tryDoMaskModal`（:250）建的 `modalLayer`——`createGraph` 画 **GRoot 全屏**、自动绑 `setTouchUpFunc(close)`（touchEffect 10043）、`self._parent:addChild` 压在面板之下；Conf 写 `modalType=NOT_MASK` 或 `notMaskTouch` 时不建/不绑。②组件内策划放的 `clickbg` Graph——尺寸=组件设计尺寸（常见 1280x720，`rel→PARENT[Width+Height]` 只跟父组件不跟 GRoot），**必须面板 `getBtnConf` 自己绑** `["clickbg"]={onTouchUp=function() self:close() end}`；`base.lua:85 regBtn` 只绑 conf 里列出的名字，base 层不兜底（全项目带 clickbg 的弹窗 DefendDetail/CastleDefendDetail/Act1065ForceDetail 等全是自己绑的）。弹窗本体靠 `maskBlockTouch` 挡住 clickbg。

**`onInit` 的 `center(true)` 只居中不拉伸**：PANEL_WINDOW 弹窗保持设计尺寸，宽屏下组件左右必露出 modalLayer 的边。**症状"点弹窗外只有屏幕边缘能关"= clickbg 漏绑**（GVGTeamInfo 案，12-16 仅 s5 修，其余 7 个赛季副本未绑）；"边缘也不能关"= modalLayer 被关。模糊（BLUR_MGR）是屏幕后处理，全覆盖≠点击全覆盖。新接 PANEL_WINDOW 弹窗：层级导出里有 `clickbg` 节点就必须绑，log 出现 `clickbg:not found` 即没绑上。细节见 session gvg_2026-12-16_teaminfo_clickbg_mask。

## 部曲交换编队完整性口径（仅 s5；2026-12-17 沉淀）

**服务端 `c_gvg_req_my_force` 固定返回 5 条槽位，未编的队是空 heroList 占位条目**——任何 `#getMyForceList() < Const[5]` 式的条数判断都会漏判。统一用 `GVG_DATA.getInst():isMyForceComplete()`：`#my_force >= Const[5]` 且每队 `#heroList >= #IDX_2_POS(3)`（`my_force` 含 isTrusted 的已交换队）。

**页面接入**：
- `GVGPreparation` refresh：`accessState` 三级 `not isRosterLocked → NOT_LOCKED(1)` / `not isMyForceComplete → UNFINISHED(2)` / `VIEW(0)`；`depositState.LACK_FORCE` 用 `not isMyForceComplete()`；`accessState=2` 时 txtClaimCredits 强制 0/0
- `GVGHomePage` entryState=4（主力未编队）同用 `isMyForceComplete()`
- `GVGCommissionControlPanel.xml` 状态 2 齿轮：btnGoPool(Look pages 1,2 不可摸)、txtAccessReason(Disp pages 1,2,3 + gearText page2「请先完成自身编队」)、btnReturnAll 仅 page1 受限

**可操控次数 X/Y**：`getClaimCreditsMax()=max(0, Const[5] − getHoldForceCnt())`，`getClaimCredits()=max(0, Const[5] − getHoldForceCnt() − #agent)`；`getHoldForceCnt` 只数非 isTrusted 且 heroList>=3 的有效部曲。`GVGPreparation` 的 txtClaimCredits 与 `GVGCommissionPool` 的 txtControlledCount/txtClaimCredits 都是 X/Y，恒等 X(已操控)+Z(可获取)=Y(上限)；5 队未换出 0/0，换出1队 1/1。

**GVGExchangeReceivedRow.btnChange 显形**：显示条件 = HaveChange(兵种 Lv ≥ CONST.UNLOCK_SP_LV=3) AND returnState=0。12-16 r412935 前 XML 带 visible="false" 且无 gearDisplay2 → 齿轮无法翻 visible，永不可见；r412935 删除 visible=false 并加 gearDisplay2，运行时 bytes r412966 已同步（解析确认 vis=True、Disp HaveChange[1] + Disp2 returnState[0]）。排查子节点齿轮可复用 `D:\tmp\gvg_row_gear_check.py <fui.bytes> <Component>`。细节见 session gvg_2026-12-17_commission_formation_checks。

## 相关会话

- [gvg_2026-11-24_schedule_page_integration.md](../sessions/gvg_2026-11-24_schedule_page_integration.md) — 赛程页接入(11-16~11-24，仅 s5)：my/score/final 三赛程协议、页面自持缓存与懒加载守卫、在途防抖只置位不清、getDisplayDivId 兜底一赛区、areaCount 多份控制器、淘汰赛 round/bracketType 映射与 comboArea 赛区切换、积分榜弹窗与资料页排名、入场到点刷新定时器、not virtual list / 已删控制器两类报错
- [gvg_2026-12-17_commission_formation_checks.md](../sessions/gvg_2026-12-17_commission_formation_checks.md) — 部曲交换 accessState 未完成编队接入、可操控次数 X/Y、depositState/entryState 占位条目判断修复、btnChange 显形排查（12-16~12-17，仅 s5，语法/静态/bytes 核对未进游戏）
- [gvg_2026-10-16_s1_framework.md](../sessions/gvg_2026-10-16_s1_framework.md) — 战场框架搭建+接入配置+战队协议调试（含新场景接入 checklist、联调断连分析）
- [gvg_2026-12-15_formation_settroopsnew.md](../sessions/gvg_2026-12-15_formation_settroopsnew.md) — 编队页迁到 SetTroopsNew(11-26~12-15，仅 s5)：乌巢编队 1:1 移植路线、文件内 proxy、单队保存/撤主将解散、兵力 Const[18]、满级口径、专精切换面板、Location=14、FGUI 悬空引用排查与齿轮 vs visible 两层开关、未进游戏验证
- [gvg_2026-10-29_teamhome_ui.md](../sessions/gvg_2026-10-29_teamhome_ui.md) — GVGTeamHome 战队主界面 UI 全流程接入（SUB_PANEL 架构/协议/兜底刷新/浮层菜单/坑）
- [gvg_2026-10-20_s5_lookat_camp_tower.md](../sessions/gvg_2026-10-20_s5_lookat_camp_tower.md) — s_look_at 视野上报调试指令、camp/tower 建筑接入(s5)、uforce 联调排障（含"协议收到但实体不显示"检查顺序、需求文档落盘）
- [gvg_2026-10-21_map_cmdinput_drag.md](../sessions/gvg_2026-10-21_map_cmdinput_drag.md) — 换 battle_102 地图+边界推导、场景内 wiz 指令框、拖拽下令(单选)、s_gvg_fmove/fattf 验证与测试法
- [gvg_2026-11-24_lobby_ui_full.md](../sessions/gvg_2026-11-24_lobby_ui_full.md) — 局外 UI 全流程：进度条/对阵卡状态机(matchState 16态+entryState 5态)/入场链修通/编队交换独立页化/队长转让/结算公示/对时坑/DataMgr 重构适配
- [gvg_2026-12-02_commission_exchange_ui.md](../sessions/gvg_2026-12-02_commission_exchange_ui.md) — 部曲交换页/获取池/部曲详情弹窗/更换兵种全量接入：页面组件地图、四列表数据模型与请求时机、选曲卡片 State/MyOp 判定、可获取次数公式、setComTroopHero 适配、FGUI 齿轮读法、静态核对流程、未确定事实清单
- [gvg_2026-12-09_team_member_menu_vice.md](../sessions/gvg_2026-12-09_team_member_menu_vice.md) — 战队页成员体系(11-25~12-09，仅 s5)：MemberRow 控制器(c1/actionState/isSelf)、GVGMemberMenu 8 页权限与踢人规则、副队长权限同队长、移交队长两步链、解散/取消报名确认弹窗、identity 控制器、c_gvg_sync_team 推送重拉、成员排序、浮层菜单定位、比较函数 and-or 陷阱
- [gvg_2026-12-14_schedule_page_fixes.md](../sessions/gvg_2026-12-14_schedule_page_fixes.md) — 赛程页排障与修复(仅 s5)：GVGAreaMatchRow gearIcon customData 覆盖默认图原理、积分赛未匹配误判轮空与虚拟列表战力残留、淘汰赛空结构体判空(getValidTeam)/slotState=3/待开战真实时间/胜败者组晋级名额卡统一 renderQuadCard 固定 state=5
- [gvg_2026-12-16_teaminfo_clickbg_mask.md](../sessions/gvg_2026-12-16_teaminfo_clickbg_mask.md) — GVGTeamInfo 弹窗点外关闭只在屏幕边缘生效（12-16，仅 s5 修）：根因 getBtnConf 漏绑 clickbg；PANEL_WINDOW 两层机制（基类 modalLayer GRoot 全屏自绑 close + 组件内 clickbg 需面板自绑、base 不兜底）、center(true) 不拉伸宽屏露边、模糊全覆盖≠点击全覆盖、排查口诀与新接弹窗 checklist

## 交接包（2026-11-03 全量重新核实后产出；2026-11-04 增补）

`D:\xiang.liu1\Desktop\gvg_client_study_bundle_2026-11-03.zip`（工作目录 gvg_bundle_work：docs 00~10 + 41 lua + 62 pto + 10 tbl + FGUI 层级导出）。**以包内文档为准的后续核实结论**：①TEAM_CHANGE_PTOS=12（不含 invite/cancel_apply，见 teamhome session 勘误）；②s5 局内演进为拉取式叠加（部队整表→gameplay._troopInfoTbl[pos]，GvGTroopList 面板随 start 自动开关）；③s1↔s5 框架差异 7 文件，s3/s6/s7/s8/s9/s1001 为与 s1 基本一致的旧副本；④正式活动入口未接（仅 qcdata 调试+聊天卡片，jumpLibrary GVG 分支绕过 GVG_MGR 不可用）；⑤BUILD_TYPE_TOWER 无定义→中心将台刷成望楼；s_gvg_caution_move 未导出→菜单 nil call；⑥编队/交换/锁定/五队校验/委托/星级快照曾全未实现但 FGUI 组件已交付——**⑥已被 2026-11-04 服务端协议大交付改变**：s5 gvg_war 89 个 pto（netpconf 注册 86，**rank 三件套 s_gvg_req_rank/c_gvg_sync_rank/s_gvg_cancel_look_rank 未注册**），新增 s_gvg_enter→c_gvg_enter(state,sceneId,groupId)（取代 req_gvg_scene；**客户端 mgr.lua 忽略 state，失败可能死循环重发**）、投放 put/领取 take/归还 give_back/召回 recall（全 forceIdList→裸 state）、池查询 req_force、my_force(带 locked)/my_trust_force/my_agent_force、save_force、match_event/match_msg、sync_score/score_board、rank 族、tower_sync_occ_group；s1 netpconf 同步至 48 全注册；entMgr camp 改按 groupId 判己方。**协议设计评审（myApplyList 拆分/码表/四动词语义/trust-agent 方向/sync 配对等 11 组建议）在 docs/10_协议设计建议.md，可直接发服务端**。⚠️netpconf 按协议名 grep desc 会误判未注册（大量 desc 与协议名不符如"player login ok"），**核对注册必须按 fPath 路径 grep**。
