---
project: gvg
date: 2026-11-06 ~ 2026-11-24
seasons: 仅 s5（分支 2026_09_24_gvg，用户自行合并其他赛季）
description: GVG 局外 UI 全流程接通——五格进度条/对阵卡全状态机/入场链修通/编队与交换独立页化/转让队长/结算公示/对时坑/DataMgr 重构适配
related_projects:
  - project_gvg
---

# GVG 局外 UI 全流程 (s5) - 首页状态机/入场/独立页/转让/结算

## 本次任务
GVGLeagueTeam 包局外界面从骨架接通到可全流程跑：进度条、对阵卡 16 态 matchState + 5 态 entryState、前往战场入场链、编队/部曲交换独立页、队长转让弹窗、结算公示、SERVER_TIME 对时适配、DataMgr"memlist 下沉 TeamPage"重构的全量适配。

## 改动文件（全 s5）
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | panel/gvg/GVGHomePage.lua | 进度条(server startTime 锚点+Duration 反推)/对阵卡状态机/结算公示(preparationEntry 双向)/btnHomeAction 三态/btnViewDivision 赛区名/btnViewSchedule/onServerTimeChanged 钩子 |
| 改 | panel/gvg/GVGTeamPage.lua | calcProfileState 阶段优先/互换双向对调/取消报名 toast/txtArea 查表赛区名/btnQuit 队长分流转让/c_gvg_transfer 单注册/MEMBER_CHANGE_PTOS |
| 改 | panel/gvg/gvgDataMgr.lua | match_info/divId 缓存+TEAM_CHANGE_PTOS 合并(用户重构)+reqStageDerivedData 阶段衍生拉取+match_info 无队门禁+getDivisionName 查表 |
| 新 | panel/gvg/GVGFormation.lua | 编队独立页(用户后续自行实现完整流程) |
| 新 | panel/gvg/GVGPreparation.lua | 部曲交换独立页(layoutMode=独立窗口) |
| 新 | panel/gvg/GVGCaptainSelect.lua | 队长转让弹窗(候选 create 参数传入) |
| 改 | panel/Conf.lua | GVG_CAPTAIN_SELECT/GVG_PREPARATION/GVG_FORMATION 三注册 |
| 改 | panel/gvg/GVGTeamHome.lua | getter 转发(getMemberList 走 TeamPage)/InitFunc 开面板 syncServerTime |
| 改 | module/gvg/gameplay.lua | closeLobbyPanels 补 tryClose GVG_TEAM_HOME(进场不关会叠局内 UI) |
| 改 | module/gvg/GVGCommission.lua | bind(root, isStandalone) 支持 layoutMode 两态 |

## 关键决策
### GVGHomeContent view 七态映射（现行）
- ENDING(6)→SETTLEMENT(5) 判在 teamInfo **之前**（无队玩家结算期也看冠军展示，赛区默认 getDisplayDivId() 兜底一赛区）
- teamInfo: DIV_ANN(3)→2 / >=SCORE_ROUND(4,5)→3(对阵) / 其他→1
- 无队: >=MATCH(2)→MISSED(4, groupmissedUI+btnViewSchedule 跳赛程页) / →NO_TEAM
### matchState 判定序（status 字段接入后）
- BYE 优先于 myResult（轮空结算若带 WIN 不被误显"本场胜利"）→ `now<startTime→7 / 到点→8`
- 无 oppTeam 或 status==NONE → 0 待匹配（**待匹配与轮空都 oppTeam=nil，靠 status 区分**）
- myResult WIN/LOSE→5/6；startTime<=now→3 正式进行（原代码错设过 2，已修）；更早→1
### entryState 新五态 [尚未开场,首发可入场,候补不可入场,本人已入场,主力未编队]
- 判定序: 非starter→2 / **isEntered→3**(gvg_member_info.isEntered 随 memlist 下发) / 持有<Const5→4 / →1
- UI 删了"交换缺队/编队不合法/已结束"三态；已结束由 matchState 胜负态+comActions Disp 齿轮整体隐藏
### isSignUp 阶段后不可靠
- calcProfileState/refreshTeamSummary 的阶段分支(>=MATCH/>=DIV_ANN)**不再 AND signed**：报名截止后队伍还在=已进本届；原写法导致积分赛仍显示"报名队长达标"+赛后冒出报名按钮
### 进度条时间锚点
- 锚 c_gvg_req_stage 的当前阶段 startTime，其余格子按 ActStage.Duration[k+1] 反推/顺推（Duration[1..7]↔PRE..ENDING）；配置表 StartTime 弃用（联调服时间与配置漂移）
- 分组格跨 MATCH+DIV_ANN 两阶段，跨格累加按途经阶段数走
### 入场链铁律
- btnEnterBattle 必须 `GVG_LIB.tryEnterGameplay()`：裸发 s_gvg_enter 时 gameplay 单例未创建→c_gvg_enter 无监听者→回包丢弃不切场景；还绕过 _bReqSceneId 防重
- closeLobbyPanels 三件套 MAIN_UI/TROOP_LIST/**GVG_TEAM_HOME**（从首页进场不关会叠在局内 UI 上）
### SERVER_TIME 对时（GM 改服务器时间场景）
- getCurrServerTime=登录快照+本地钟推算，只登录/切场景/部分GM操作对时；GM 改时间后客户端永远"达不到 startTime"
- 修法: GVGTeamHome InitFunc 开面板 syncServerTime + GVGHomePage registerHookEvent(onServerTimeChanged)→onDataChanged 重算（门槛/倒计时/定时器全按新钟重排）
### DataMgr 重构适配（用户侧重构，代码已对齐）
- TEAM_LEVEL+MEMBER_LEVEL 合并 TEAM_CHANGE_PTOS(15协议,state==1→仅拉 base)；**memlist 下沉 GVGTeamPage 自持**(InitFunc 监听+reqMemberList+MEMBER_CHANGE_PTOS={reply_apply,reply_invite})；getInst 走 GLOBAL_MGR.getMgr(TYPE.GVG_DATA)
- getMemberList 链: GVGVHomePage→TeamHome 转发→teamPage:getMemberList()；GVGCaptainSelect 用 **create 参数传候选**（照 GVGTeamInfo 弹窗先例），不依赖面板内部状态
### 结算公示（另一 AI 迁到面板层，评审保留）
- GVGHomePage 自持 _endingMap+initEndingNetEvents+ensureEndingInfo 懒加载防重(_pendingEndingReq)；view 切 SETTLEMENT 才拉；回包直达 refreshSettlement

## 可复用模式
- **getBtnConf 的 widgetPath 判断法**: 看层级导出里按钮缩进在哪个组件下，widgetPath 从那写起（comTeamSummary 内的 btnApplyList/btnHomeAction/btnViewDivision 必须带；comHome 根的直接子节点不用）。不写不报错，静默绑不上
- **UI_FUNCLIB.initCombox(panel, path, conf)**: conf={titleId(自动多语言),value,touchFunc(方法名字符串)}，程序化 setValue 不触发 onChange；照 GateInfo 先例
- **同一 handler 重复注册协议会被拒**: 独立监听+协议表循环都含同一协议名时，第二个被拒(警告"重复注册协议事件")且其逻辑失效——合并到一处（c_gvg_transfer 教训）
- **协议回执三路监听架构**(现行): DataMgr TEAM_CHANGE_PTOS→拉 base / TeamPage MEMBER_CHANGE_PTOS→拉 memlist / 页面 toast——不同 handler 实例不算重复
- **无队玩家协议门禁**: 服务端无队请求会报错的协议(req_match_info)，reqStageDerivedData 里 `if self._teamInfo then` 拦
- **赛区名查表**: 协议 divId 是 Division 表主键，Name 字段才是语言 id→GVG_DATA.getDivisionName()；不能直接 getStringById(divId)
- **编辑互撞**: 用户频繁手改+另有外部 AI 改代码+UI 包频繁更版——每次 Edit 前重读原文；层级导出与运行时不符时先查加载源（guiTemplate 散文件 vs assets/res bundle vs 打包体，曾出现运行侧旧包占位文案）

## 注意事项
- GVG_WAR_STAGE: PRE0/TEAM1/MATCH2/DIV_ANN3/SCORE_ROUND4/FINAL_ROUND5/ENDING6（s1/common/const.lua 共享）
- GVG_SCHEDULE_STATUS: NONE0/WAIT1/FIGHT2/END3/BYE4/ABSENT5（const:1478）——match_info.status 复用它
- gvg_match_info 字段: round/startTime/bracketType/myResult/myTeam/oppTeam/myRank/oppRank/status；isEliminated 服务端已删（客户端从未用过）
- 弹窗层武器库: GVGCaptainSelect(t00036 候选行 CaptainOptionRow layout=3)/GVGTeamInfo 传参模式 PANEL.create(nil, name, args...)
- 编队/交换独立页: GVGFormation(e2100b)/GVGPreparation(GVGPreparationContent nhb66q, layoutMode=独立窗口显 imgBg+comHeader)；原 GVGTeamContent 第四态(赛前编队与交换)代码已拆除待 UI 删
- **勘误(2026-12-02 重读代码)**: `module/gvg/GVGCommission.lua`（bind(root, isStandalone)）已不存在，layoutMode 两态逻辑随之移除；交换页现在直接以 GVGPreparationContent 作独立面板（Conf 的 GVG_PREPARATION）。后续接入见 session gvg_2026-12-02_commission_exchange_ui
- **勘误(2026-12-09 重读代码)**：①GVGCaptainSelect 已从候选人列表改成纯确认框，create 参数只有一个回调（`PANEL.create(nil, "GVG_CAPTAIN_SELECT", cbFunc)`），不再传候选列表；移交入口移到成员菜单的「移交队长」。②资料页 btnQuit 不再按队长分流转让，直接 `s_gvg_quit()`；队长走 `btnDismiss` → `GVGDismissTeam` 确认框 → `s_gvg_dismiss()`。③管理页（comManage）的双栏选择互换（enterManage/_editMain/_editSub/selectManageMember/btnSave）已全部删除，改成逐行开 GVGMemberMenu。④成员菜单 permission 现为 8 页、MemberRow actionState 现为 3 页。现状见 session gvg_2026-12-09_team_member_menu_vice
- 首发互换: 调整名单页 selectManageMember 差栏分支必须双向对调（先各自 remove 再互插对方原下标），单边搬移会两栏人数不守恒
- 排查"显示文案不对"先确认运行时加载的包版本（guiTemplate/打包体/bundle 三源），层级导出只代表导出时那份

## 关联文件
| 角色 | 路径 |
|------|------|
| 首页状态机 | s5/panel/gvg/GVGHomePage.lua |
| 战队页/成员列表宿主 | s5/panel/gvg/GVGTeamPage.lua |
| 数据层 | s5/panel/gvg/gvgDataMgr.lua |
| 转让弹窗 | s5/panel/gvg/GVGCaptainSelect.lua |
| 编队/交换独立页 | s5/panel/gvg/GVGFormation.lua / GVGPreparation.lua |
| 入场链/大厅面板 | s5/module/gvg/gameplay.lua(closeLobbyPanels) |
| 对时 | base/module/time/serverTime.lua |
| 协议 | s5/common/protocol/gvg_war/*.pto、tbl/gvg_match_info.tbl、tbl/gvg_member_info.tbl(isEntered) |
| 配置 | autocode/GVG/GVG.lua(ActStage)、GVG_CN_1.lua(Division/Const) |

## 已知问题（已核实的中性陈述）
- comHeader 的返回按钮 UI 未交付（GVGFormation/GVGPreparation 用 BACK_BTN_PATHS 常见名兜底+PHONE_BACK）
- 战队解散(s_gvg_dismiss)无 UI 入口——2026-12-09 已接：资料页 btnDismiss → GVGDismissTeam 确认框 → s_gvg_dismiss()（见 session gvg_2026-12-09_team_member_menu_vice）
- 对阵卡 qualificationState/remindState/btnAlternate(前往观战) 未接，等对应协议
- matchState 的准备期可入场(2)与对阵预告(1)未按准备期窗口细分（窗口时长口径未定，现 startTime 前均显示 1）
- entryState 尚未开场(0)在未开赛时与无对手共用，准备期窗口口径同上
