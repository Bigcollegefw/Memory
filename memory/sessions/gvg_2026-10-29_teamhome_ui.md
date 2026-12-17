---
project: gvg
date: 2026-10-16 ~ 2026-10-29
seasons: s1
description: GVGTeamHome 战队主界面 UI 全流程接入——SUB_PANEL 架构/协议接入/统一兜底刷新/浮层菜单/UI 更版坑
related_projects:
  - project_gvg
---

# GVG 战队主界面 UI 接入 (GVGLeagueTeam 包 gvgl2026)

## 已交付（全部在 s1/panel/gvg/，Conf 注册 GVG_TEAM_HOME/GVG_TEAM_INFO/GVG_FLAG_PICKER/GVG_APPLY_LIST/GVG_ANNOUNCE_EDIT）

| 文件 | 职责 |
|---|---|
| GVGTeamHome.lua | 主面板：page[首页0/我的战队1/赛程2]控制器+listNav导航+数据层(_stageInfo/_teamInfo/_memberList)+TEAM_CHANGE_PTOS统一兜底 |
| GVGHomePage.lua | 首页：view六态简版映射(缺口⑥待完整口径)/五阶段条/comTeamSummary摘要(status 8态全通)/`btnCreateTeam→切TEAM页+开创建弹窗`/btnApplyList→GVG_APPLY_LIST |
| GVGTeamPage.lua | 我的战队：加入列表(本地搜索/战力排序/TeamCard+registerState报名角标)→详情弹窗apply；战队资料(左信息卡 state 10态+btnRegister报名+成员列表主力/候补tab+4态排序[战力降/升/在线优先/离线优先]+isOnline行态+unionName联盟名+txtOnlineCount+btnEditDeclaration)；调整首发(comManage双栏)；成员菜单浮层(permission 3态)；btnQuit退出 |
| GVGTeamInfo.lua | 创建/详情二合一弹窗：s_gvg_create(name,flagId,announce)/详情 viewState 4态(已申请态+btnAction 申请/取消一钮两用+btnContactLeader 私聊直跳)；**12-16 仅 s5 补绑 `clickbg`**（点外关闭只在屏幕边缘生效的根因，见 session gvg_2026-12-16_teaminfo_clickbg_mask） |
| GVGFlagPicker.lua | 选旗：DATA_FLAG.getUserFlagList() 前6面，FlagUI 资源 |
| GVGApplyList.lua | 队长审批：req_apply/reply_apply/3态真排序[战力降/升/申请时间=服务端顺序]/行显示 power+unionName |
| GVGAnnouncementEdit.lua | 宣言编辑弹窗(2026-10-30)：预填当前宣言/90字计数/s_gvg_set_announce，入口 btnEditDeclaration |

页面模块注册在 s1/module/global.lua（GVG_HOME_PAGE/GVG_TEAM_PAGE/GVG_SCHEDULE_PAGE，lazy）；调试入口 qcdata(F10) gvg▼页"打开GVG战队主页"。

## 架构决策（有讨论过程，勿改回）

1. 三分页内容**内嵌**在 GVGTeamHome 组件树（comHome/comTeam/comSchedule，page 控制器切显隐）——**不走 subComPanel 挂载**（挂载按 Conf 再实例化内容组件会 UI 重影）
2. 每页一个文件 = `SUB_PANEL.clsSubPanel:Inherit()` 绑定内嵌组件（MainUI 的 createSubPanel 先例，`widgetPath={"comTeam"}`）
3. 数据层极简：主面板统一请求/订阅，子面板 `getMainPanel():getXxx()` 取用；膨胀后再抽 DataMgr（ui_panel_pattern 决策树 L1 起步）
4. **TEAM_CHANGE_PTOS 统一兜底**：变更回执 state==1 → `s_gvg_req_base()` + 有队再 `s_gvg_req_memlist(teamId)`。原因：服务端不保证变更后推 sync_team（实测审批通过不推，原缺口⑦）。子面板只做自己的 UI 反馈。**⚠️2026-11-03 逐行核实（gvgDataMgr.lua:66-71）：实际 12 项，不含 invite/cancel_apply——本文件早前"13 回执（含 invite）"的说法有误**；cancel_apply 的刷新由 GVGTeamPage.lua:131-136 面板自理
5. 成员菜单浮层 = ArenaTroopEdit.toggleTroopStateTipsPanel 模式：`FGUI_HELPER.createObject` + 挂 asCom() + 全屏透明 `FGUI_NODE_BASE.createGraph()` mask 接管点外关闭 + `setWidgetChildIndex` 压层

## 协议要点（gvg_war，s_=请求/c_=回包）

- **set_starter = 全量首发名单**（已确认）：单人调替补 = 当前 starter 列表 ± 该人
- 2026-10-28 服务端新交付：`s_gvg_set_announce(announce)`（宣言，原缺口⑩闭环）/ `s_gvg_cancel_apply(teamId)`+回包带teamId / gvg_apply_info +**power+unionName**（⑨大半闭环）/ gvg_member_info +**isOnline**（③闭环）
- 2026-10-30 服务端新交付(两批)：gvg_team_info +**isSignUp**(bool 报名态) / gvg_member_info +**unionName**(string 联盟名) / 新协议对 **s_gvg_sign_up()无参→c_gvg_sign_up(state)**（报名动作）/ **c_gvg_req_list +myApplyList**(string[]，我已申请的 teamId)。**人数达标无服务端字段，客户端自判 memberCnt>=30**（TEAM_MEMBER_SIGN_MIN）。仍未给：赛区字段(areaId/赛区名)、名单锁定规则+每场锁定时间、⑥阶段语义文档
- **s_gvg_invite 新参数**（发送侧已接 2026-10-30）：`tarUserId`(直邀=对方免审直接入队) + `chatTypeList`(byte[]，编号**与钓鱼等聊天分享协议一致**=COMMON_CONST.CHAT_*(1世界 2联盟 5州府)；早前交付口径"1世界2州府3联盟"系错误已废弃) + `privateList`(私聊好友uid[]) + `chatIdList`(预留)。服务端生成聊天卡片；发送侧复用 CHAT_SHARE 链路（见开工清单1）
- 邀请接收方 UI = **聊天卡片（GVGShareCard 350x160）直接操作**，无独立邀请列表组件；卡片含旗帜/战队名/总战力/操作文案(txtAction)
- USER_INFO 面板看玩家主页：`PANEL.create(nil,"USER_INFO",3,userId)`（TYPE: 1MY/2MY_CHAT/3OTHER_CHAT）；跨服成员能否查到资料待验证

## 坑（都已踩过）

1. **UI 包更版会重构容器层级**：10-27 版删了 comNoTeam（按钮平铺到根+Group 显隐）、MemberRow 扁平化（删 comPerson 层，控制器移到行根）。**UI 更新包后必须重新导 fgui_hierarchy 并 diff 行模板结构再改代码**
2. GList itemRenderer 实际签名 `func(owner, idx, item)`——闭包写 `function(_, idx, item)`；冒号方法 `(idx, item)` 也对
3. netpconf.lua 是 GBK 编码，Read 可读、**Edit/Write 会拒**——协议结构只能读
4. 测试号所在赛季服决定加载哪季代码（getRealSeason 读存档）——**必须 s1 服测**，否则 conf nil（PANEL_CONFIG.getConfByName 拿不到）
5. 旗帜复用联盟表：`DATA_FLAG.getUnionFlagById(flagId).FlagUI` / 可选列表 `getUserFlagList()`（PlayersUnion==1）
6. 搜索输入：`setChanageFunc` 回调内用 `getText()` 重取（不依赖回调参数）
7. quit 后加入列表不刷新 → onDataChanged 无队分支失效 `_allList` 并重拉（同页 view 切换不触发 onSwitchPage）
8. enterManage 必须 `self._editMain, self._editSub = {}, {}` 重置，否则二次进入重复累加

## 仍开放缺口（编号沿用在代码 TODO 里）

① ~~我已申请战队列表~~ ✅2026-10-30 myApplyList(c_gvg_req_list 第二返回值)到货已接：TeamCard applyState 角标 / GVGTeamInfo 详情-已申请态(初始由 GVGTeamPage 传 myApplied，回包切 viewState)+btnAction 一钮两用(申请 s_gvg_apply/取消 s_gvg_cancel_apply，文案 Text:viewState 齿轮切)+btnContactLeader 联系队长=`CHAT_LIB.createNewChannel({leaderUId},true,true)`(全项目私聊跳转标准写法，无需新协议)。**残留：首页 noTeamUI txtApplyCount 已申请数+btnJoinTeam 红点——数据在 team 页 req_list 里，需主面板持 myApplyList+无队时拉 req_list，且 txtApplyCount 有 Disp2:noticeState 齿轮显隐不明待查**
② create/apply/reply_*/kick/quit/set_starter 等 state 码表（**全部暂按 1=成功**）
⑤ 名称/宣言字数与敏感词（暂本地限 12/90；中文字数按字节偏大）
⑥ 阶段→首页 view 完整映射 + baseTime 语义（新 GVG_WAR_STAGE 七态已进 const.lua:8623）。**⑧接的"待分区=MATCH起/已分区=DIV_ANN起"推导口径也卡⑥确认**
⑧ ~~战队报名状态~~ ✅2026-10-30 isSignUp 到货已接：comProfile state 10态(calcProfileState: isSignUp×达标memberCnt>=30×阶段推导，队长档=报名期+2/其余+1)/TeamCard registerState(0/1态，**"名单已锁定"第3态仍缺锁定规则**)/成员菜单 permission 三态(队长×报名: 2已报名隐藏踢出)/btnRegister→s_gvg_sign_up/首页 status 8态全通/editState 锁定态仍缺规则。**残留：赛区字段(已分区txtArea空)、锁定规则**
其余已闭：③在线(isOnline) ⑨申请列表(power/unionName) ⑩宣言(set_announce)——三个均含 UI 侧，2026-10-30 接完

## 下一步开工清单（新会话直接做）

1. ~~invite 发送侧~~ ✅2026-10-30 已完成，**2026-11-02 协议两连变**：①口径变更——tarUserId 弃用、直邀判权挪服务端（按发送者是否队长决定私聊卡片 cardType），客户端统一单次 `s_gvg_invite(cts,pl,{})`；②**服务端已从 .pto 物理删除 tarUserId（4参→3参）**，send() 调用已同步 3 参（⚠️协议删参必跟，否则参数错位全发错目标）。其余不变：chatMsgSendArgs clsGvgTeamInvite（事件号 GVG_TEAM_INVITE=78）+ GVGTeamHome.tryShareInvite()（37403 门禁 + `PANEL.create("CHAT_SHARE",{noShowChatPanel=true, canShowChannelType=世界/州府/联盟/私聊})`）+ 入口 GVGHomePage.btnHomeAction/GVGTeamPage.btnInvite。**渠道编号定案（终版，勿再翻）**：**与钓鱼一致**——send() 用 COMMON_CONST.CHAT_*（1世界 2联盟 5州府）。早前交付口径"1世界2州府3联盟"系错误、已废弃（用户确认；服务端口径沟通由用户负责。教训：该口径曾与 CHAT_CHANNEL 枚举 WORLD=1/AREA=2/UNION=3 巧合吻合而被误判为真，巧合吻合≠证据）
2. ~~聊天卡片渲染~~ ✅2026-10-30 已完成（接收半边三注册）：**chatMessage.lua** shareMsgTbl + `[GVG_TEAM_INVITE]=true`；**chatLibrary.lua** shareMsgRenderer_gvgTeamInvite（setComShare 挂 GVGLeagueTeam/GVGShareCard + getExtendArgs 读 teamId/teamName/flagId/power/inviterName/cardType + 点卡**先弹 GVG_INVITE_CONFIRM 二次确认**(需求②) 再分流：cardType=2 直邀 s_gvg_reply_invite(teamId,true) 直入 / 否则 s_gvg_apply(teamId) 审批，乐观 toast+TODO state 码表）+ SHARED_MSG_RENDERER 注册 + LATEST_SHARED_MSG"[GVG]战队邀请"（硬编码 TODO 多语言）。确认弹窗=新文件 GVGInviteConfirm.lua+Conf GVG_INVITE_CONFIRM（Confirm 包 Confirm 组件，照 MysticDoorUnlockConfirm 模式 CONFIRM_OK/NO 回调）。**extendStr 实际下发(11-02 联调)**：`{ teamId, name, power, flagId, isLeader }`——无 cardType，**isLeader=发送者是否队长**即直邀信号（与清单 cardType 等价、名称不同）；渲染器已做双形状兼容（teamName/name、cardType/isLeader），邀请人名走 msgObj:getUserName()。**isLeader 语义待确认**：若公共频道卡也是 true（原始事实而非直邀标记），直接用会全服免审——已防御性叠加"卡片在私聊频道"条件（两种语义下都对）。power=0 待问（没算还是测试数据）。⚠️联调问题(10-30下午)→**11-02 闭环**：队长直邀联盟成员收不到卡/两边私聊频道未出现——根因=服务端 tarUserId 路径不建私聊不推卡（客户端日志 s_gvg_invite("uid",{},{},{}) 证明发出无误）；解法=口径变更见开工清单1（tarUserId 弃用、统一走 privateList、判权在服务端）。客户端链路经验留档：CHAT_SHARE_PERSON 联盟成员tab→选无频道者建**临时频道**（chatDataMgr createTemporaryChannel 类型UNDEFINED，发完即清；私聊频道要服务端推消息后才真实出现）。⚠️另必测：不开 GVG 面板收卡（跨包组件加载时机）
3. ~~三小闭环~~ ✅2026-10-30 已完成：GVGAnnouncementEdit 宣言弹窗（新文件+Conf 注册 GVG_ANNOUNCE_EDIT+TEAM_CHANGE_PTOS 补 c_gvg_set_announce）/ 申请列表 power+unionName 显示+3态真排序 / 成员列表 isOnline 行态+txtOnlineCount+btnSortStatus 状态排序（在线/离线优先，sortMode 4态全接）
4. ~~cancel_apply~~ ✅2026-10-30 已接（GVGTeamInfo btnAction 一钮两用：已申请态发 s_gvg_cancel_apply，回包切回可申请态；GVGTeamPage 监听 c_gvg_cancel_apply 重拉 req_list 刷角标）
5. ~~GVG 数据层抽取~~ ✅2026-11-02：触发信号①（聊天卡片点击消费本队数据）成真。**panel/gvg/gvgDataMgr.lua → 全局 GVG_DATA**（用户定向：放 panel 目录照 Act1105 先例、命名不带 team 留扩展；曾短暂放 module/gvg/teamDataMgr.lua 叫 GVG_TEAM_DATA，同日搬迁改名）。单例 getInst；基类 **GLOBAL_MGR.clsMgrBase**（照 Act1105DataMgr，自带 registerNetEvent；初版误照战场 clsObject 惯例手写 EVENT_HANDLER 包装，用户指出后换基类删包装——clsObject 不带 registerNetEvent，UI 数据层选 clsMgrBase/module 战场选 clsObject 别混）。gvgLibrary EVENT+**OnGvgDataChanged** + global.lua 注册（GVG_LIB 行后）+ GVGTeamHome 瘦身（InitFunc 改 hook 订阅+reqAll，getter 转发，删 initNetEvent/setTeamData，子面板零改动）+ chatLibrary 本队判定改走 GVG_DATA。⚠️改名时 hook 过滤器/注释里的旧名必须同步——枚举改名而过滤字符串没改=静默不刷新。GVGTeamInfo 弹窗自持 _teamInfo（create 参数）不受影响
6. ~~2026-11-02 服务端新交付~~ ✅已接（SVN diff 图确认）：①s_gvg_invite **物理删除 tarUserId**（4参→3参，send() 已同步，见1）；②新增两对空参协议 **req_division_info→divName(赛区名) / req_team_rank→rank(战队排名)**——GVG_DATA 加监听+缓存+getDivisionName/getTeamRank、reqAll 带上两请求；GVGTeamHome 转发 getter；GVGTeamPage.refreshProfile 接 comProfile 已分区态：txtArea=divName、txtRank="排名 N" + rankState 控制器（**暂定口径：积分赛=stage==GVG_WAR_STAGE.SCORE_ROUND(4)，非积分赛 txtRank 整行隐藏，判定依据待确认**；GVG_WAR_STAGE: PRE0/TEAM1/MATCH2/DIV_ANN3/SCORE_ROUND4/FINAL_ROUND5/ENDING6）。netpconf 四条已注册（无需手改，GBK 只读）
7. ~~btnHomeAction 一钮两用~~ ✅2026-11-03 修复：首页摘要按钮带 `Text:status` 齿轮换文案——status=1(队长可报名)时显示"报名"应发 `s_gvg_sign_up()`(空参，照 GVGTeamPage.btnRegister 直发先例)，其余队长态(0未达标/2已报名)显示"邀请"走 tryShareInvite。refreshTeamSummary 缓存 `_summaryStatus` 供点击分流；报名成功→c_gvg_sign_up(已在 TEAM_CHANGE_PTOS)→req_base 重拉→status 转 2，文案自动切回"邀请"
8. ~~被动入队/离队推送~~ ✅2026-11-25 已接（仅 s5）：`c_gvg_sync_enter_team(teamId)`（队长审批通过后推给申请者）/ `c_gvg_sync_quit_team(teamId)`（踢人后推给当事人）——GVG_DATA 监听→只 `s_gvg_req_base()`，**页面层零改动**，GVGTeamPage.onDataChanged 按 teamInfo 有/无自动级联（有队→ensureMemberList+PROFILE；无队→清缓存+JOIN+req_list）。不弹提示（协议只带 teamId 分不清申请通过/接受邀请；用户口径：只处理队员在 GVG 页面时的刷新，接受邀请者不在页面、队长侧暂不管）。race 有防护：memlist 回包监听按 myteamId==teamId 过滤，被踢后晚到的成员列表被丢弃。**遗留一条**：①`c_gvg_sync_team`（服务端全量推战队+成员）在 s5 无任何监听，用户定先不管。（曾误记"战队频道成员列表依赖 GVGTeamPage 的回包监听"——**错**：clsGvGTeam 自己监听 c_gvg_req_memlist 按 teamId 过滤存 `_userList`[chatChannel.lua:1854]，与面板无关；错因 grep 只搜了 `_memberList` 没搜到 `_userList` 就下结论。**教训：判"某协议没人监听"前必须直接 grep 协议名本身，别从字段名反推**）**s5 架构现状（11-25 重读）**：GVG_DATA 改 GLOBAL_MGR.TYPE 注册（getInst=GLOBAL_MGR.getMgr）、成员列表下沉到 GVGTeamPage 页面私有（_memberList/_memlistLoaded/_pendingMemlistReq）、DataMgr 新增 divId/scoreRankMap/matchInfo/编队四表(my/agent/trust/pool force)、TEAM_CHANGE_PTOS 现为全量只拉 req_base、页面层各自按需 reqMemberList
9. 遗留 TODO 见各文件注释：区服名映射(srvId)、头像装扮设置、GVGChangeLog 变更记录、editState 锁定态、阶段映射。**经验：联调期间用户频繁手改代码+删注释，Edit 前必须重读原文**
10. **勘误(2026-12-09 重读代码)**：本文件里「成员菜单 permission 三态」「调整首发 comManage 双栏互换」「4 态排序[战力降/升/在线优先/离线优先]」「c_gvg_sync_team 在 s5 无监听」均已过时——现为 permission 8 页、管理页逐行开成员菜单、表头三态排序（未筛选/降序/升序）、s5 已监听 c_gvg_sync_team 并重拉。现状见 session gvg_2026-12-09_team_member_menu_vice
