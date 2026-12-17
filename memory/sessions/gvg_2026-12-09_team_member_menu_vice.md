---
project: gvg
date: 2026-11-25 ~ 2026-12-09
seasons: 仅 s5（分支 2026_09_24_gvg，用户自行合并其他赛季）
description: 战队页成员体系全量接通——isVice 身份角标(c1)、actionState 3 态、GVGMemberMenu 8 页权限(队长/副队长)、移交队长(副队长目标两步链)、解散/取消报名确认弹窗、identity 控制器、管理页改为逐行成员菜单、成员排序、c_gvg_sync_team 推送、浮层菜单定位
related_projects:
  - project_gvg
  - project_fgui_package
---

# 战队页成员菜单与副队长体系 (s5) - 身份/权限/移交/解散/取消报名/排序/定位

> 路径均相对 `Assets/StreamingAssets/script/`。UI 事实以 2026-12-08 的层级导出为准（`.claude/fgui_hierarchy/GVGLeagueTeam.md`）。

## 本次任务
把战队资料页/管理页的成员行接到新 UI：显示队长/副队长角标，按「我是谁 × 点的是谁 × 能不能踢人」决定成员菜单显示哪一页，接入设置副队长、移交队长、解散战队、取消报名，并让其他成员收到服务端推送后刷新。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | s5/panel/gvg/GVGTeamPage.lua | 成员行统一渲染/成员菜单 8 页/身份与权限/移交衔接/解散与取消报名入口/排序/浮层定位/sync_team 监听 |
| 改 | s5/panel/gvg/gvgDataMgr.lua | 文件头 `MEMBER_ROLE` + `getMemberRole(info)`；同步推送循环补 `c_gvg_sync_team` |
| 重写 | s5/panel/gvg/GVGCaptainSelect.lua | 由候选人列表改成确认框，关闭时回调调用方 |
| 新 | s5/panel/gvg/GVGDismissTeam.lua | 解散战队确认框 |
| 新 | s5/panel/gvg/GVGCancelRegister.lua | 取消报名确认框（带「提交中」态，自己发协议自己监听回包） |
| 改 | s5/panel/gvg/GVGApplyList.lua | 申请行 `comPerson` 的 `c1` 固定设 2（申请者无身份） |
| 改 | s5/panel/gvg/GVGHomePage.lua | 摘要状态改按「队长或副队长」；取消报名改弹 `GVG_CANCEL_REGISTER` |
| 改 | s5/panel/Conf.lua | 注册 `GVG_DISMISS_TEAM`、`GVG_CANCEL_REGISTER` |
| 改 | Assets/Editor/FGUIHierarchyExporter.cs | `Disp2`（GearDisplay2）也导出可见页 |
| 改 | .claude/fgui_fields.md | 补 `Disp2` 页的读法 |

## UI 现状（GVGLeagueTeam 包）

### MemberRow `t00002`（成员行，三个地方共用）
- 控制器：`actionState`[详情,无操作,选中] · `layout`[成员列表,紧凑调整,申请信息区域,候选信息区域] · `onlineState`[在线,离线,不显示] · `c1`[队长,副队长,成员] · `GvGinside`[未入场,已入场] · `HasBegin`[否,是] · `isSelf`[其他人,自己]。行高 82。
- `c1` 角标全在 UI 里配好（`n4` 组 Disp:c1[队长,副队长]、底图 Icon:c1、文字 Text:c1），Lua 只设 `c1`。
- `imgSelected` 挂 Disp:actionState[选中]。
- `btnAction`：Disp:actionState[详情,…,选中,…] + XY:layout + Size:actionState + Disp2:layout[成员列表,紧凑调整]。成员列表布局行宽 740、按钮 x=650；紧凑布局行被列表压成 487 宽、按钮 x≈387。**两种布局按钮位置不是等比缩放。**

### GVGMemberMenu `t00019` 的 `permission` 8 页
| 页 | 页名 | 显示的按钮 |
|---|---|---|
| 0 | 仅查看 | 详情 |
| 1 | 副队长未报名管理 | 详情 / 调为候补 / 踢出 |
| 2 | 副队长已报名管理 | 详情 / 调为候补 |
| 3 | 队长未报名可任命 | 详情 / 调为候补 / 任命副队长 / 移交队长 / 踢出 |
| 4 | 队长未报名可撤销 | 同上，任命按钮文案变撤销 |
| 5 | 队长已报名可任命 | 详情 / 调为候补 / 任命副队长 / 移交队长 |
| 6 | 队长已报名可撤销 | 同上，文案变撤销 |
| 7 | 副队长本人辞职 | 详情 / 辞去副队长 |

- 按钮名：`btnDetail` `btnMoveGroup` `btnKick` `btnSetVice` `btnResign` `btnTransferCaptain`。
- `imgMenuBg` 挂 Size:permission，**菜单高度随页变**；`btnKick` XY:permission；`btnSetVice` Text:permission；`btnMoveGroup` Text:memberGroup[主力,候补]。
- 页名里的「未报名/已报名」是旧口径，实际判定已改成「阶段 + 报名状态」，见下文规则。

### GVGTeamProfileContent `t00061`
- `state` 10 页：0 报名队员未达标 / 1 报名队员达标 / 2 报名队长未达标 / 3 报名队长达标 / 4 已报名队员 / 5 已报名队长 / 6 待分区队员 / 7 待分区队长 / 8 已分区队员 / 9 已分区队长。
- `identity`[队长,非队长]（资料页按它切换显示解散还是退出战队，设法见下文规则）：
  - `btnDismiss` Disp:state[2,3,5,7] + Disp2:identity[队长]
  - `btnQuit` Disp:state[0~5] + Disp2:identity[非队长]
  - `btnManage` `btnEditDeclaration` `btnRegister` `btnApplyList` `btnCancelRegister`：Disp2:identity[队长,非队长]
- 排序按钮 `btnSortPower` / `btnSortStatus` 自带 `state`[未筛选,降序,升序]，三个图标 icon_01/02/03 按 state 切换。

### GVGTeamManageContent `t00062`
- `listMain`(126,115 487x499) / `listSub`(661,115 487x405)，item 都是 MemberRow；另有 `listMainReadOnly` / `listSubReadOnly`（代码里隐藏）；`btnBackFromManage`。
- 原来的双栏选择互换、保存、首发不足提示已从 UI 和代码里删除，管理页改成和资料页一样逐行开成员菜单。

### 三个弹窗（文案都由 UI 配，Lua 不设）
- `GVGCaptainSelect` `t00036`：`txtMsg` `txtMsgSub` `btnConfirm` `btnCancel` `btnClose` + `bgCommon.close`。
- `GVGDismissTeam` `t00076`：`txtMsg` `txtCondition` `btnOk`(确认解散) `btnNo`。
- `GVGCancelRegister` `t00079`：`state`[确认中,提交中]，`txtMsg` `btnOk`(确认取消) `btnNo`(返回)。
- `CaptainOptionRow` `t00037` 组件还在包里，但已没有弹窗引用它。

## 规则（用户逐条定案）
### 身份
- 队长没有独立字段：`info.userId == teamInfo.leaderUId`；副队长看 `gvg_member_info.isVice`。
- `GVG_DATA.getInst():getMemberRole(info)` 返回 0 队长 / 1 副队长 / 2 成员，直接当 `c1` 的页索引用。
- `gvg_member_info` 字段：userId/name/srvId/userIcon/userTitle/userIconFrame/gender/power/starter/isOnline/unionName/isVice/isEntered。

### 权限
- **副队长权限同队长**：资料页走队长那组 `state` 页（管理成员、编辑宣言、报名参赛、取消报名、申请列表都能用），首页摘要也按队长状态算。
- **仅队长能做**：任命/撤销副队长、移交队长（菜单里这几个按钮只在队长页）、解散战队。
- **踢人**：未报名 且 阶段 < MATCH；报名阶段内取消报名后恢复；阶段未知时不能踢。
- **已入场成员（isEntered）无操作**：行 `actionState=1`，点按钮没反应（不开菜单、不能调主候补、不能被移交或任命）。
- **`actionState`**：1 只用于已入场；2 只用于菜单打开时被选中的行，菜单关闭还原成 0。
- **菜单页的兜底**：队长点自己→仅查看；副队长点自己→辞职页；副队长点队长或其他副队长的行→仅查看（UI 没为这几种组合单独设页）。
- **`identity`**：队长设 0，其他人都设 1。资料页按「队长 / 非队长」显示解散或退出战队。

### 移交队长
- 入口只有成员菜单的「移交队长」→ 弹 `GVG_CAPTAIN_SELECT` 确认。
- 目标是普通成员：直接 `s_gvg_transfer(uid)`。
- 目标是副队长：先 `s_gvg_set_vice(uid, false)`，**等撤销成功的回包到了再发** `s_gvg_transfer(uid)`；撤销失败则提示并停止。衔接用 `_pendingTransferUid` 存在战队页里。

### 协议与回包
| 协议 | 参数 | 回包 |
|---|---|---|
| s_gvg_set_vice | tarUserId string, isSet bool | c_gvg_set_vice(state) |
| s_gvg_transfer | tarUserId string | c_gvg_transfer(state) |
| s_gvg_dismiss | 无 | c_gvg_dismiss(state) |
| s_gvg_cancel_sign_up | 无 | c_gvg_cancel_sign_up(state) |
| （推送）c_gvg_sync_team | teamInfoList[], memberInfoList[] | — |

- 战队页：set_vice / kick / set_starter / transfer / reply_apply / reply_invite 成功 → `reqMemberList()`；收到 `c_gvg_sync_team` 且是自己战队 → `reqMemberList()`。
- 数据层：`TEAM_CHANGE_PTOS`（不含 set_vice）和 `c_gvg_sync_enter_team` / `c_gvg_sync_quit_team` / `c_gvg_sync_team` → 只 `s_gvg_req_base()`。
- 成员列表回包后走 `getMainPanel():onDataChanged()`（三个分页一起刷），首页摘要依赖它更新「我是不是副队长」。

### 排序
- 资料页默认：队长 → 副队长 → 成员 → 服务端原顺序。
- 点战斗力/状态表头：降序 → 升序 → 回默认。状态相同再比战力（降序），最后按默认顺序，保证不随刷新互换。
- 管理页两个名单固定按战力降序，不跟随表头状态。
- 实现是 `table.sort(sorted, less)`，`rank[info] = 角色 * 100000 + 原下标` 当次级键。

## 关键决策
### 移交弹窗保留回调写法，解散/取消报名弹窗自己发协议
- **选了**: `GVGCaptainSelect` 只负责确认，关闭时 `ReleaseFunc` 回调，协议由战队页发。
- **原因**: 移交给副队长是两步，弹窗一关监听就销毁；放战队页衔接，弹窗点确认就能立刻关。取消报名有「提交中」态要等回包，所以它自己监听；解散是单步，直接发完关闭。
- **没选**: 弹窗自己监听（项目里名字带 Confirm 的弹窗约 12 个用回调、8 个自己监听，两种都算惯例）。

### 收到 c_gvg_sync_team 当「变了」的信号，重拉而不是直接用推送数据
- **原因**: 符合「回执重拉受影响列表、不用页面改数据层缓存」的原则；其他赛季是直接 `setTeamData(teamInfoList[1], memberInfoList)`。

### 菜单定位用坐标换算，不用列表坐标
- **选了**: `rowItem:transformPoint(0, 0, com)` 取行在页面里的实际位置；`btnAction:transformPoint` 取按钮位置当横向锚点，菜单右边固定在按钮左侧 22 像素；纵向居中到行，再夹到 `[0, 面板高 - 菜单高]`。
- **原因**: `getXY()` 是列表内容坐标，滚动时不变；菜单组件自身高度固定 182，齿轮改的是背景图高度。
- **没选**: 按列表宽度算横向位置（紧凑布局和成员列表布局的按钮位置不成比例，会盖住按钮）。

## 可复用模式
- **成员行统一渲染**：`renderMemberRow(info, item, layout)`，资料页传 0、管理页传 1，控制器全部在一处设。
- **回调确认弹窗**：`InitFunc(cbFunc)` 记回调；确认按钮 `_confirm = true` 后 `close()`；`ReleaseFunc` 里 `self._cbFunc(self._confirm)`。`PANEL.create(nil, name, cbFunc)` 的参数是按位置传给 `InitFunc` 的。
- **带提交态的弹窗**：`GVGCancelRegister`——点确认切 `state=1` 并发协议，回包成功 `close()`，失败切回 `state=0`；`_submitting` 防重复点击。
- **浮层菜单**：`FGUI_HELPER.createObject` → `com:addNativeChild` → 设控制器 → 全屏透明 `createGraph` mask 接管点外关闭 → `setWidgetChildIndex` 压层；打开时把行设成选中态，重绘列表前先关菜单（虚拟列表会复用行）。
- **按真实坐标定位浮层**：项目里 `UI_FUNCLIB.createPopComPanel`（uifunclib.lua）和 tips 模块用的也是 localToGlobal / transformPoint 这一类换算，不要拿 `getXY` 直接加。
- **临时打印定位**：静态推不出来时，打印「Lua 里的数据」和「实际渲染用的数据」两处，一次区分是数据错还是没重绘。

## 注意事项
- **`a and b or c` 陷阱**：`return isAsc and oa < ob or oa > ob` 在 b 为 false 时会落到 c，比较函数变成「两边都小于」，自相矛盾。后果：`table.sort` 把 nil 传进比较函数（本引擎不报 invalid order function，而是越界取到 nil），冒泡排序则排错。方向分支一律写 `if ... then return ... end return ...`。
- **别从局部打印外推整体**：打印只输出前两个成员时不能下「全部离线」的结论。判断在线人数就直接数。
- **二级显隐（GearDisplay2）**：是「关联控制器显隐」，有自己的可见页，用 `condition` 决定和主显隐取且（0）还是或（非 0）；GObject 里是 `connected = gearDisplay.connected; if (gearDisplay2) connected = gearDisplay2.Evaluate(connected)`。2026-12-03 起层级导出直接列出：`Disp2:c[页…]` 且、`Disp2:c||[页…]` 或、`[*]` 全部页。
- **引擎的虚拟列表**：给 `numItems` 赋相同值也会立即强制刷新，已在显示的行会重新调用渲染函数（`needRender = forceUpdate`）；滚动是移动内容容器，行自身坐标不变。
- **`getWidgetChild` 按名字找子节点**，和显隐无关，隐藏的按钮也能绑事件。
- **原生库**：`Assets/Plugins/x64/slua.dll`，Lua 5.1.5；工程里没有它的源码，本机也没有 `strings`，读文本用 `grep -a -o`。
- **用户会删掉解释性注释**：只留「不看会出错」的那种。
- **临时目录被终端占用删不掉**：先 `cd` 出去再删。

## 关联文件
| 角色 | 路径 |
|------|------|
| 战队页（成员行、菜单、排序、定位） | s5/panel/gvg/GVGTeamPage.lua |
| 数据层（身份换算、推送重拉） | s5/panel/gvg/gvgDataMgr.lua |
| 移交确认框 | s5/panel/gvg/GVGCaptainSelect.lua |
| 解散确认框 | s5/panel/gvg/GVGDismissTeam.lua |
| 取消报名确认框 | s5/panel/gvg/GVGCancelRegister.lua |
| 首页摘要 | s5/panel/gvg/GVGHomePage.lua |
| 面板注册 | s5/panel/Conf.lua |
| 协议 | s5/common/protocol/gvg_war/{s,c}_gvg_{set_vice,transfer,dismiss,cancel_sign_up}.pto、c_gvg_sync_team.pto、tbl/gvg_member_info.tbl |
| 层级导出器 | Assets/Editor/FGUIHierarchyExporter.cs（DescribeGears） |
| 字段速查 | .claude/fgui_fields.md |
| 引擎参考 | Assets/FairyGUI/Scripts/UI/GList.cs、GObject.cs、Gears/GearDisplay2.cs、base/module/node/fguiNode/base.lua(transformPoint) |

## 已知问题（已核实的中性陈述）
- 开赛后（SCORE_ROUND / FINAL_ROUND）成员行状态列显示「未入场 / 已入场」，状态排序仍按在线状态比较；是否改成跟随状态列，用户未定。
- `c_gvg_sync_enter_team` / `c_gvg_sync_quit_team` 在数据层只重拉战队基础信息，战队页只对 `c_gvg_sync_team` 重拉成员列表；服务端在入队、退队时若不同时推 `c_gvg_sync_team`，其他客户端的成员列表不会自动刷新。
- 战队页当前没有 `c_gvg_quit`、`c_gvg_dismiss` 的监听，这两个操作失败时没有提示（成功由数据层重拉战队基础信息）。
- 申请列表 `GVGApplyList` 的行固定 `c1=2`：`gvg_apply_info` 只有 userId/name/srvId/power/unionName，申请者没有队长/副队长身份。
