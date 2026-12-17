---
project: gvg
date: 2026-11-16 ~ 2026-11-24
seasons: 仅 s5（分支 2026_09_24_gvg，用户自行合并其他赛季）
description: GVG 局外赛程页接入——my/score/final 三赛程协议与 GVG_SCHEDULE_STATUS 状态机、页面自持缓存与懒加载、赛区切换与未参赛兜底一赛区、淘汰赛 round/bracketType 映射、积分榜弹窗 GVGScoreRank、入场到点刷新
related_projects:
  - project_gvg
  - project_fgui_package
---

# 跨服GVG联赛 (仅 s5) - 赛程页接入

## 本次任务
把 GVG 局外赛程页（`GVGSchedulePage` ← `GVGScheduleContent t00043`）从骨架接到可用：积分赛（我方赛程逐轮 + 赛区总览按轮）与淘汰赛三视图对阵树、赛区切换；配套积分榜弹窗、未参赛玩家兜底一赛区、战队页列表刷新策略、首页入场到点刷新。内容为 2026-12-17 重读代码后的现状。

## 改动文件（全 s5）
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | panel/gvg/GVGSchedulePage.lua | 赛程页主体：积分赛（我方赛程逐轮 + 赛区总览按轮）、淘汰赛三视图对阵树；协议监听 / 缓存 / 按需请求；状态推导；赛区切换 |
| 新 | panel/gvg/GVGScoreRank.lua | 积分榜弹窗（`GVG_SCORE_RANK`） |
| 改 | panel/Conf.lua | 注册 `GVG_SCORE_RANK`（packName GVGLeagueTeam / comName GVGScoreRank） |
| 改 | panel/gvg/gvgDataMgr.lua | 新增 `getDisplayDivId()` |
| 改 | panel/gvg/GVGHomePage.lua | view 判定把 ENDING→SETTLEMENT 放在 teamInfo 判断之前；`btnEnterBattle` / `btnFormationPreview` 绑定 |
| 改 | panel/gvg/GVGTeamPage.lua | 战队列表刷新策略（`_hadTeam` 边沿 + 进页拉最新） |

## 关键决策

### 1. 赛程协议：按用途拆三协议
- **选了**：按视图分别请求三个协议

| 协议 | 请求 | 回包 | 消费方 |
|---|---|---|---|
| my_schedule | `(divId)` | `(divId, matchList[])` 我方全轮次 | 积分赛「我方战队赛程」 |
| score_schedule | `(divId, round)`，`round=0` = 当前轮 | `(divId, curRound, matchList[])` | 积分赛「赛区总览」按轮 |
| final_schedule | `(divId)` | `(divId, curRound, matchList[])` 全量 | 淘汰赛三视图 |

- `for_caller` 是按 netpconf 生成的函数表（`base/initnetwork.lua`）：协议 pto 被删除后对应函数为 nil，调用点要同步清理。

### 2. 赛程缓存归页面
- **选了**：`GVGSchedulePage` 自持 `_scheduleMap`（淘汰赛）/ `_myScheduleMap` / `_scoreScheduleMap`，页面内 `initScheduleNetEvents()` 自注册三个回包监听；`reqXxxIfNeeded → reqDataIfNeeded(reqKey, hasCache, doReq)` 按需请求
- **原因**：赛程只被赛程页消费，放数据层会变成"没进赛程页也发请求"
- **score 缓存按轮分桶**：`_scoreScheduleMap[divId] = {curRound, rounds[round]}`，回包按条目自带的 `round` 整体覆盖对应轮（不叠加）；`round=0` 的请求在该赛区已有缓存后不再重发
- 回包 `divId <= 0` 不缓存（`isValidDivId`）

### 3. 懒加载守卫 `_pageOpened`
- **选了**：`ensureScheduleData` 开头 `if not self._pageOpened then return end`，`onSwitchPage` 才置 true
- **原因**：`GVGTeamHome:InitFunc → createSubPanel → SUB_PANEL.create → conf.cls:New(...)`，三个子面板在主面板打开时就全部创建并各自执行 `InitFunc`，不是切到该页才建。不设守卫时停在首页就会发赛程请求
- **按阶段的请求分工**：淘汰赛只拉 `final_schedule(当前淘汰赛赛区)`；积分赛拉 `my_schedule`（仅入队）+ `score_schedule(scope 赛区, 0 当前轮 + 选中轮)`

### 4. 在途防抖表只置位不清空
- **选了**：`_pendingReqs[reqKey] = true` 之后不在 `onDataChanged` 里清，数据到达后靠 `hasCache` 挡重复
- **原因**：`OnGvgDataChanged` 由任何 GVG 回包广播；请求在途时被别的回包触发广播，清掉在途标记就会重复下发

### 5. 当前轮来源
- **选了**：`score_schedule` 回包 `curRound` 优先；没有回包时本地 `calcCurRound`（FIGHT 场次所在轮 > 已开赛最大轮 > 1）
- 首次拿到赛程（`_roundLocated`）把积分赛轮次页签定位到当前轮
- 积分赛轮数读配置 `DATA_GVG_MOD.getMatchIntervalList(season, SCORE_ROUND)` 的条数（`getPointsRoundCnt`，缺省 8），`onDataChanged` 里条数变化会重设三个列表的 `setItemsNum`

### 6. 未参赛玩家：`getDisplayDivId()` 兜底一赛区
- **选了**：gvgDataMgr 的 `getDisplayDivId()`（`_divId > 0` 用本队赛区，否则 `getDivisionList()` 第一个）；赛程、结算公示、积分榜弹窗的默认赛区统一走它，真实分区语义用 `getDivisionId()`
- **原因**：未入队 / 未分区时 `division_info` 回 `divId = 0`。Lua 里 `0` 是真值——`self._divId or 1` 求值仍是 0，`if not divId` 也拦不住，赛区兜底必须显式写 `divId > 0`
- **配套**：
  - 赛程页在分区回包 `<= 0` 时默认切「一赛区总览」（`_scopeAdjusted`）
  - `my_schedule` 仅入队才拉（无队回包必空，「我方战队赛程」固定空态）
  - 首页 view 判定 `stage >= ENDING → SETTLEMENT` 放在 `teamInfo` 判断之前，无队玩家结算期也看冠军展示

### 7. 战队列表刷新（GVGTeamPage）
- **选了**：`_hadTeam` 边沿——"有队→无队"（退出 / 被踢 / 解散）才失效列表并重拉；`onSwitchPage` 无队时每次进页 `s_gvg_req_list()` 拉最新（别人新建的战队进页可见）
- **原因**：`onDataChanged` 由任何 GVG 数据回包广播，在里面无条件重拉会让每条赛程回包都带出一次 `s_gvg_req_list`
- 停留在战队页期间要实时刷出新战队，现有协议没有推送信号（是否处理属产品决策）

### 8. 淘汰赛 (bracketType, round) → UI 位置
- **定案映射**：`round` 是 UI 全局轮次 1~6（场数 4/4/3/1/1/1 = 14 场）；`WINNER` r1 / r2 / r3，`LOSER` r2 / r3 / r4 / r5，`FINAL` r6。败者组从 round = 2 起
- 胜者组决赛 W3 同时出现在胜者组视图与四强决赛视图（设计如此）；`comTeam1` 组件有问题不接
- 细节（`renderQuadCard`、保持服务端顺序、空结构体判空）见 project_gvg「双败 14 场结构」与 session gvg_2026-12-14_schedule_page_fixes

### 9. 淘汰赛赛区切换
- **选了**：根级下拉 `comboArea`（`initKoAreaCombo` / `refreshKoAreaCombo` / `onKoAreaChanged`，用 `UI_FUNCLIB.initCombox`），仅淘汰赛阶段可见
- `_koDivIdx` 是当前赛区下标，分区回包后一次性定位本队赛区（`_koAreaAdjusted`），`getKoDivId()` 供 `refreshKnockout` / `ensureScheduleData` 使用
- 是否有三赛区 = Division 配表行数（`getDivisionList()`），与协议无关

### 10. `areaCount` 控制器有多份
- **选了**：`refreshAreaCount` 同时设根级与 `comPoints` 两份 `areaCount`[两赛区,三赛区]
- **原因**：`GVGScheduleContent` 根级与 `comPoints` 各有一份同名控制器，FGUI 齿轮只绑祖先链上的控制器，节点绑不到另一份

### 11. 页面结构与两类运行时报错
- 积分赛范围页签：固定按钮 `btnScopeOwn` / `btnScopeArea1~3`（第三赛区按钮挂 `areaCount` 齿轮）
- 淘汰赛：三视图（`roundIndex`[胜者组,败者组,四强决赛]）对阵树（`GVGBracketMatchCard` 列表 + `comFinal` / `comTeam0` + `GVGFinalsCard` × 4）
- **`FairyGUI: not virtual list`**：GList 没调过 `virtualize` 就调 `refreshVirtualList()`，C# `GList.RefreshVirtualList` 直接抛
- **控制器被 UI 删除后仍调 `setControllerIndex`**：`GComponent:setControllerIndex` 是 `getController(name).selectedIndex = index`，无 nil 保护，会 index nil

### 12. 积分榜
- 协议：`s_gvg_req_score_rank(divId)` → `c(divId, updateTime, rankList[])`，条目 `gvg_score_rank_info{rank, teamId, name, flagId, power, score}`
- **选了**：弹窗与资料页各自消费。弹窗 `GVG_SCORE_RANK`（`GVGScoreRank.lua`，赛程页 `btnOpenRank` 打开，PANEL_WINDOW）页面自持 `_rankMap[divId]`；资料页「排名」由 `GVGTeamPage:ensureScoreRank()` 自拉本队赛区，`getMyTeamRank()` 在榜里查本队 teamId
- 晋级名额读 `getLeagueConst(7)`；赛区页签两套列表 `listAreas`（三赛区）/ `listTwoAreas`（两赛区）；`txtUpdatedAt` ← 回包 `updateTime`

### 13. 首页入场与到点刷新
- **口径**：`match_info.startTime` = 准备期开始 = 入场窗口起点；正式比赛进行中仍可进；`oppTeam == nil` 的待匹配与轮空靠 `status` 区分（`BYE` = 轮空，其余 = 待匹配）
- **入场**：`btnEnterBattle` 走 `GVG_LIB.tryEnterGameplay()`，entryState 五态含 `isEntered`——见 session gvg_2026-11-24_lobby_ui_full
- **到点刷新**：`GVGHomePage:refreshStartTimer` 每次刷新先 `self:removeTimer(self._startTimer)`，再 `self._startTimer = self:createOnceTimer(fn, leftTime + 1)`，到点 `s_gvg_req_match_info()` + `onDataChanged()`；另挂 `onServerTimeChanged` 钩子重算。`c_gvg_match_event` 推送的 eventType 码表未知，到点刷新不依赖它

## 可复用模式

### 1. 子面板自持协议缓存（页面独占的数据用这套，不进 DataMgr）
```lua
-- InitFunc
self._pendingReqs = {}
self:initXxxNetEvents()

function clsPage:initXxxNetEvents()
	self:registerNetEvent("c_xxx", function(self, divId, list)
		if not (divId and divId > 0) then
			return
		end
		self._cacheMap[divId] = list or {}
		self:onDataChanged()
	end)
end

function clsPage:reqDataIfNeeded(reqKey, hasCache, doReq)
	if hasCache or self._pendingReqs[reqKey] then
		return
	end
	self._pendingReqs[reqKey] = true
	doReq()
end
```
SUB_PANEL 基类自带 `registerNetEvent` / `registerHookEvent` / 定时器，页面可以直接用。

### 2. 展示赛区 vs 真实赛区
- `GVG_DATA.getInst():getDisplayDivId()`：给请求参数和默认选中项用，未分区回落一赛区
- `GVG_DATA.getInst():getDivisionId()`：给"我的赛区"标记用，0 表示未分区

### 3. SUB_PANEL 一次性定时器
`self._startTimer = self:createOnceTimer(func, duration)` 返回句柄，`self:removeTimer(handle)` 取消；子面板 `release` 时基类自动 `_timerHandler:release()`。

### 4. getBtnConf 的 key 不必等于按钮名
`regBtn` 有 `widgetPath` 就按路径找，否则按 key 找，找不到只打印 `<name>:not found` 不报错。同名按钮用不同 key 区分：对阵卡内 `btnFormation` 与首页根级 `btnFormation` 重名，前者用 key `btnFormationPreview` + `widgetPath = {"comBattlePreview", "btnFormation"}`。

## 注意事项
- **判「bug」前先核对架构**：代码与自己先前的写法不一致时，先 grep 该字段 / 方法的定义、初始化、消费三处，确认是否为用户重构，再决定改不改
- 赛程页与积分榜的旗面贴 `ComNewFlag.ldrFlag`（原因见 auto-memory「FGUI ComNewFlag 旗面是 ldrFlag」）
- 带 Text 齿轮的字段由控制器切页覆写，必须先 `setControllerIndex` 再 `setText`
- 后续 UI 新增的「奖励赛」阶段（`stage`[积分赛,淘汰赛,奖励赛]、`comReward`、`s/c_gvg_req_bonus_schedule`）不在本 session 范围；`GVGSchedulePage.lua` 现行只有阶段切换与按钮选中态（`REWARD` 时 `ensureScheduleData` 直接返回）

## 关联文件
| 角色 | 路径 |
|------|------|
| 赛程页 | s5/panel/gvg/GVGSchedulePage.lua |
| 积分榜弹窗 | s5/panel/gvg/GVGScoreRank.lua（Conf.lua `GVG_SCORE_RANK`） |
| 数据层（赛区 getter） | s5/panel/gvg/gvgDataMgr.lua（`getDisplayDivId` / `getDivisionId` / `getDivisionList` / `getDivisionName`） |
| 广播转发 / 子面板创建 | s5/panel/gvg/GVGTeamHome.lua、base/module/fairyGUI/panel/base.lua(`createSubPanel`)、subPanel.lua(`create` / 定时器) |
| 战队页 | s5/panel/gvg/GVGTeamPage.lua（`_hadTeam` / `ensureScoreRank` / `getMyTeamRank`） |
| 首页对阵卡 / 入场 / 结算 | s5/panel/gvg/GVGHomePage.lua |
| 协议 | s5/common/protocol/gvg_war/{s,c}_gvg_req_{my,score,final}_schedule.pto、{s,c}_gvg_req_score_rank.pto、tbl/gvg_schedule_info.tbl、tbl/gvg_score_rank_info.tbl |
| 常量 | s1/common/const.lua（`GVG_SCHEDULE_STATUS` / `GVG_MATCH_BRACKET_TYPE` / `GVG_MATCH_RESULT_TYPE`） |
| 配置 | autocode/GVG/GVGMod.lua（`getDivisionTbl` / `getMatchIntervalList`）、GVG_CN_1.lua（Division / MatchRound） |
| FGUI 层级导出 | .claude/fgui_hierarchy/GVGLeagueTeam.md（GVGScheduleContent / GVGPointRow / GVGAreaMatchRow / GVGBracketMatchCard / GVGScoreRank / GVGRankRow） |

## 已知问题（已核实的中性陈述）
- `_pendingReqs` 只置位不清：某次赛程请求没有回包时，该赛区 / 轮在本次面板生命周期内不会重发，重开面板才重拉
- `GVGScoreRank:renderRankRow` 只给本队行贴旗（取 `getTeamInfo().flagId`），其他行清空；`gvg_score_rank_info` 带 `flagId` 字段但未被使用
- 根级 `areaScope`[一赛区,二赛区,三赛区] 控制器被 `refreshKoAreaCombo` 设置，但层级导出中没有节点挂它的齿轮
