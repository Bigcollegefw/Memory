---
project: gvg
date: 2026-12-02
seasons: 仅 s5（分支 2026_09_24_gvg，用户自行合并其他赛季）
description: GVG 局外部曲交换页(GVGPreparation)/获取池(GVGCommissionPool)/部曲详情弹窗(GVGTroopsDetail) 全量接入——选曲浮层多选与卡片状态机、两行渲染、详情协议、更换兵种、可获取次数公式
related_projects:
  - project_gvg
  - project_gameplay_cache
  - project_fgui_package
---

# GVG 部曲交换页 / 获取池 / 部曲详情 (仅 s5) - 交换 UI 全量接入 (2026-11-26 ~ 12-02)

## 本次任务
把 GVGLeagueTeam 包里的部曲交换界面从「骨架 + 多处崩溃」接到可用：交换页左右两栏、选曲浮层（单选/多选、卡片状态）、获取池列表与右侧详情、部曲详情弹窗、更换兵种弹窗。

**验证状态（事实）**：本会话所有改动 AI 只做了 Lua 5.1 语法检查 + 静态核对（方法调用定义、局部函数定义顺序、节点名对照层级导出），**没有在游戏内运行过**。用户在游戏内验证并反馈过的：交换出去一队后「部曲交换」按钮仍可点、选曲浮层仍 5 张卡、`c_gvg_req_my_force` 返回顺序不按队号。

## 页面与组件地图（GVGLeagueTeam 包，前缀 ui://gvgl2026）

| 面板 | Conf 名 | Lua | FGUI 组件 | 列表项 |
|------|---------|-----|-----------|--------|
| 交换页 | GVG_PREPARATION | s5/panel/gvg/GVGPreparation.lua | GVGPreparationContent (nhb66q) | 见下三行 |
| ├ 左栏 comControl | — | — | GVGCommissionControlPanel (e21002) | listControlledTroops → GVGExchangeReceivedRow (g28002) |
| ├ 右栏 comDeposit | — | — | GVGCommissionDepositPanel (e21003) | listDepositedTroops → GVGExchangeOwnedRow (g28001) |
| └ 选曲浮层 comChooseTroops | — | — | GVGCommissionChooseTroops (e21005) | listTroops → GVGCommissionTroopCard (e21006)；武将小图标 GVGExchangeHeroIcon (g28008) |
| 获取池 | GVG_COMMISSION_POOL | s5/panel/gvg/GVGCommissionPool.lua | GVGCommissionPool (e21007) | listPoolTroops → GVGExchangePoolItem (g28003)；右侧 listHeroDetails → GVGExchangeHeroDetail (g28007) |
| 部曲详情弹窗 | GVG_TROOPS_DETAIL | s5/panel/gvg/GVGTroopsDetail.lua | TroopsDetail (t00075) | listHero → Common/ComTroopHero (oshj1a) |
| 更换兵种弹窗（非面板，createPopComPanel） | — | GVGPreparation.lua:openSoldierList | ComSoldierList (t00081) | listSoldierKind → ButtonSoldierKind (t00080) |

- 旧宿主 GVGCommission (e21001，内含 comPreparation) 无 Lua 引用，是拆独立页前的残留。
- Conf 里三个面板都带 `notBlur = true`；GVG_TROOPS_DETAIL 不带（照联盟 TEAM_TROOPS_DETAIL）。

## 协议与数据模型

**tbl `gvg_lobby_force_info`**（my_force / my_trust_force / my_agent_force / 池子 四个列表共用）：`forceId`(形如 `0308022280_2`)、`fidx`(队号 1~5)、`ownerId`(原主)、`agentId`(使用者，无人为字符串 `"-1"` 即 `COMMON_CONST.NO_USER_ID`)、`isTrusted`(已放入交换池)、`soldierType`、`heroList[{heroType, pos(-1/-2/-3), heroCard}]`。

| 列表 | 协议 | 含义 | 谁在用 | 请求时机 |
|------|------|------|--------|----------|
| 我的部曲 | s/c_gvg_req_my_force (带 locked) | **含已交换出去的队**（isTrusted=true），用户实测交换后仍 5 条 | 选曲浮层、可获取次数、depositState 判断 | 打开交换页(reqExchangeData)、四种交换操作成功、编队保存/解散/同步成功、SCORE_ROUND≤stage<ENDING 时按阶段拉、打开编队页 |
| 我操控的 | s/c_gvg_req_my_agent_force | 别人的队，被我领取 | 交换页左栏行、获取池计数与领取状态、可获取次数 | 打开交换页、四种交换操作成功、**更换兵种成功** |
| 我交换出去的 | s/c_gvg_req_my_trust_force | 我放进池子的队 | 交换页右栏行 | 打开交换页、四种交换操作成功 |
| 池子 | s/c_gvg_req_force | 池全量 | 获取池列表 | 打开获取池、点刷新 |
| 部曲详情 | s/c_gvg_req_force_detail(forceId) → gvg_force_detail_info{forceId, speed, attRange, heroInfoList} | 技能/武器/星级/移速/射程 | 详情弹窗、获取池右侧 | 打开详情弹窗、获取池选中且无缓存 |
| 更换兵种 | s_gvg_switch_force_soldier(forceId, soldierType) → c_gvg_switch_force_soldier(forceId, soldierType, state) | 我操控的队换兵种 | 交换页左栏行 | 用户点弹窗里的一项 |
| 成员列表 | s/c_gvg_req_memlist | — | **不进数据层**（GVGTeamPage 私有） | 用户明确不要在 gvgDataMgr 里用 |

**tbl `fhero_sim_info`**（详情里的武将）：`posId`(-1 统帅/-2 先锋/-3 谋略，和简表 pos 同一套，`COMMON_CONST.HERO_ID_TBL`)、heroType、grade、star、`skillList`[hero_skill_info{skillType,level,idx}]、`weaponFirmUpCnt`(<0 未解锁)、`weaponSkillTbl`[{k,v}，[1].v = 专属武器等级，-1 未解锁]、`weaponGemTbl`[道具 id]、recommendTag、heroCard。

**常量**：Const[5]=5（每名玩家可带入部队数，maxForce）；Const[18]=8000（携带部队数量，满兵 = 武将数 × 8000）；`CONST.UNLOCK_SP_LV`=3（s5/module/const.lua，特殊兵解锁等级）；`GVG_WAR_STAGE` PRE0/TEAM1/MATCH2/DIV_ANN3/SCORE_ROUND4/FINAL_ROUND5/ENDING6。

**可获取操控次数**（gvgDataMgr:getClaimCredits）= `max(0, Const[5] − my_force 里 isTrusted 为假的条数 − #agent 列表)`。对照需求文档示例：5 队未投放→0；投放 1 队→1；领取 1 队补齐→0。

**文案**：33371 = `%s队`（部曲名，同 GVGFormation；联盟用的 36525 文案相同）；`TROOP_EDIT_LIB.DEFAULT_TROOP_NAME = {6194..6198}` = 部曲一~部曲五；16310 = 部曲未完成整体编队，请先前往编队。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | s5/panel/gvg/GVGPreparation.lua | 交换页主体，见下节 |
| 改 | s5/panel/gvg/GVGCommissionPool.lua | 获取池：单槽主将、队主名、行兵种与兵力、右侧详情区 |
| 新 | s5/panel/gvg/GVGTroopsDetail.lua | 部曲详情弹窗（PANEL_WINDOW） |
| 改 | s5/panel/gvg/gvgDataMgr.lua | getClaimCredits 公式；c_gvg_switch_force_soldier 回执 |
| 改 | s5/panel/gvg/GVGFormation.lua | InitFunc(args) + setCurTPos(args.tpos)，无参默认第 1 队 |
| 改 | s5/panel/Conf.lua | 注册 GVG_TROOPS_DETAIL |

**GVGPreparation.lua 现状结构**：
- 常量表：OVERLAY / SELECT_MODE / CARD_STATE / CARD_OP / OP_RELATION / ACCESS_STATE{VIEW,NOT_LOCKED} / DEPOSIT_STATE{OK,LACK_FORCE,FULL_TRUST,NOT_OPEN=3} / PICK_STATE / RECALL_STATE / RETURN_STATE
- 局部函数：isRosterLocked(stage≥MATCH) / sortByFidx / isCardExchangeable / hasForceAgent / getCardOpState / getTroopName / renderHeroSlots / getFullSoldierCnt / renderRowSoldier / renderHeroIconList
- 方法：InitFunc / getBtnConf / openPicker / closePicker / setSelectMode / onChangeSelectMode / onPickCard / getCardState / confirmPut / refreshPicker / reqUserNames / refreshPickerState / refresh / agentRowRenderer / openSoldierList / trustRowRenderer / pickerCardRenderer

## 关键决策

### 不做「入场锁定」态，结束态也删
- **选了**：面板不判断本人是否入场，也不判断本届是否结束；accessState 只剩 可查看获取/名单未锁定 两态。
- **原因**：进 GVGCommission 的入口只在局外 UI，打开时人一定不在战场；结算期入口本身隐藏（用户定案）。UI 随后也删了「本场已锁定」「本届已结束」两页，Lua 不删会索引越界崩。
- **没选**：按 `gvg_member_info.isEntered` 加锁（做过一版，把 isEntered 下沉到 GVG_DATA，被整体否决并撤回）。

### 开放条件只看 stage ≥ MATCH
- **原因**：用户确认起点不改；终点（到淘汰赛为止）靠入口隐藏实现，不在面板里判断。

### 选曲浮层多选（对齐联盟 TeamPanel）
- **选了**：打开即单选、无已选、按钮复位；点「多选」按钮 = 切多选并全选**可交换**的卡；切回单选清空；单选点卡换选、再点取消。
- **原因**：用户要和联盟手感一致。
- **没选**：切多选时自动补满 5 张（联盟按上限补满）；GVG 只选可交换的。

### 卡片 State / MyOp（GVGCommissionTroopCard）
| 情况 | State | MyOp |
|------|-------|-----|
| 持有、编满 3 将、未选 | 0 DEPLOYED | 0 NONE |
| 持有、编满 3 将、已选 | 1 SELECTED | 0 |
| 只编 1~2 将 | 4 DISABLED（点击 toast 16310） | 0 |
| 已放入交换池、无人操控 | 4 DISABLED | 1 TRUSTED |
| 已放入交换池、有人操控 | 4 DISABLED | 2 TRUSTED_CONTROLLED（txtOpName = 操控人名） |
- **可交换** = `not isTrusted and #heroList >= 3`。
- 依据是 UI 齿轮：「已放入交换池」条要求 MyOp∈{1,2} 且 State=不可选；「当前部曲不可交换」条要求 State∈{不可选,未上阵} 且 MyOp=未委托。

### 「部曲交换」按钮的 5 队门槛在 UI 齿轮上，不在 Lua
- btnDeposit 的 gearLook：页 id 1/2/4（首次未配齐五队/已交换五队/尚未开放）为 `1,0,1,0`（透明度,旋转,置灰,可触摸）→ 置灰且不可点。Lua 的 openPicker 只判名单锁定。
- 因为 my_force 含已交换出去的队，这个条件天然只在「首次」生效，不存在交换一队后被卡住的问题。

### OpRelation（GVGExchangeOwnedRow）只用 0 和 1
- 有人操控 = 1，否则 0。「盟友操控/队友操控」是联盟残留，GVG 不区分。页 1 在 UI 里的名字是「盟友操控」，旁边的「队友」小标签绑在第 2 页所以不显示。

### 部曲名用 33371「%s队」
- 用户原话是「xx部曲」，但 GVGFormation 和联盟用的 id 文案都是「%s队」，语言表没有「%s部曲」。有武将显示「赵云队」，无武将显示默认队名「部曲一」。已向用户说明。

### 顺序：选曲浮层按 fidx 升序，两个行不排
- 服务端返回的 my_force 顺序不固定，选曲浮层用 sortByFidx 的副本渲染。
- 两个行保持服务端顺序（联盟委托同样不排）；「我操控的」是别人的队，按 fidx 排没意义（用户指出）。

### 满兵 = 武将数 × Const[18]
- 局外编队无限兵力，当前/上限填同一个值。卡片、两行、获取池行、详情弹窗共用此口径。

### 玩家名走 GameplayCache
- 队主名(ownerId)、操控人名(agentId) 用 `GAMEPLAY_CACHE_LIB.getCacheUserName` + `tryReqChatUserInfos` + 监听 `OnUserInfoChanged` 重刷。未命中留空，不用占位文案。
- 缓存层的请求队列不去重，页面里用 `_userNameReqed` 记录已请求的 id。

### 详情：两个行都走 c_gvg_req_force_detail
- 用户提出「换出去的队数据本地已有」。答复：技能/武器/星级本地有（自己的武将），移速/射程本地没有现成值。最终两行统一走协议，数值来源一致。

### 详情渲染走公共函数 UI_FUNCLIB.setComTroopHero
- 入参形状是联盟的 uteam_hero_detail_info：`{heroType, pos, grade, star, heroCard, recommendTag, skillList, weaponInfo{firmUpCnt, skillLev, gemList}}`。
- 写了一个局部转换函数 `toTroopHeroInfo(simHero)`，在 GVGTroopsDetail.lua 和 GVGCommissionPool.lua 各一份（内容逐行一致）。宝石没传（协议只有道具 id，公共函数的宝石详情需要属性）。

### 更换兵种回执：只重拉 s_gvg_req_my_agent_force
- **选了**：成功 → `for_caller.s_gvg_req_my_agent_force()`；失败 toast。
- **原因**：换兵种只改这一支部曲的 soldierType，不让部曲在列表间搬家；被换的队在「我操控的」列表里。获取池和详情弹窗每次打开都会重新请求（面板 close 即销毁）。
- **没选**：重拉全部 reqExchangeData（多发 3 个请求，不错但浪费）；改数据层缓存（过度设计，且获取池还要另加缓存作废监听）。

### 空位头像不显示
- GVGExchangeHeroIcon 里只有兵力角标组挂了 HaveHero 齿轮，头像组没挂，`HaveHero=0` 隐藏不了头像。改用 `setComHeroBaseInfo(heroIcon, INVALID_HEROTYPE, nil, {slotEmpty = true})`（项目惯用写法）。

## 可复用模式

**FGUI Check 按钮回调读到的已是点击后的状态**
- 引擎先执行 displayObject 上的 `__click`（翻转 selected → 切 button 控制器到 down 页），再执行 GObject 上的 Lua 回调。回调里直接 `isSelected()` 当新模式，不要再翻一次。程序复位用 `setSelected(false)`。
- `down` 是控制器页名，Lua 里搜不到；由 `<Button mode="Check"/>` + imgOn 的 `gearDisplay pages="1"` 实现。

**GList:setItemsNum(n) 赋相同 n 也会立即重绘**（numItems setter 末尾无条件 RefreshVirtualList）。选中态变化统一走一条刷新路径即可。

**控制器页 id ≠ 下标**
- 编辑器删页会留空洞：depositState 页 id 是 0,1,2,4；TroopCard 的 State 页 id 是 0,1,5,6,4。`setControllerIndex` 用下标，齿轮的 `pages` 用 id。改 UI 后要用层级导出核对页序，Lua 枚举跟着改。

**层级导出里的 `Disp2:X`** 是第二关联控制器（gearDisplay2），和第一个显示条件按 `condition` 组合（0 = AND）。导出不含 pages，要去策划工程 XML 读：`D:\y11\designer\branch\2026_09_24_gvg\FGUIProject\assets\GVGLeagueTeam\<Component|Button>\xxx.xml`。

**Look 齿轮的 values** 是 `透明度,旋转,置灰,可触摸`（GearLook.cs 读取顺序），可用来判断某状态下按钮能不能点。

**空武将位复位**：`UI_FUNCLIB.setComHeroBaseInfo(com, COMMON_CONST.INVALID_HEROTYPE, nil, {slotEmpty = true})`，清头像并切空位态；有武将时库函数自动把 SlotState 设回 0，虚拟列表复用安全。

**锚点弹窗**：`UI_FUNCLIB.createPopComPanel(attNode, {}, packName, comName)` 返回弹窗对象（有 release / getWidgetChild），列表项用 `PACKAGE.getItemUrl(packName, itemName)`。

**行内兵种信息**（联盟 setTroopItem 同款）：`loaderArms/imgSoldierBest1` 设图标、`txtSoliderName` setTextById、兵力 `string.format("%s/%s", cur, max)`。

**静态核对流程**（没有 luacheck，仓库无 lint 配置）：
1. `/d/Lua/lua5.1/lua -e "local f,e=loadfile([[x.lua]]); print(e or 'OK')"`
2. `comm -23 <(self:xxx( 调用) <(function clsPanel:xxx 定义)` → 只应剩基类方法
3. 局部函数先定义后使用检查（Lua local 不能前向引用）
4. `grep "self:_"` 抓 `self:_xxx` 手滑（语法合法、运行时崩）
5. 弹窗用到的 getWidgetChild 名字对照层级导出

## 注意事项 / 踩坑

- **文件被删后复原会丢修复**：GVGCommissionPool.lua 中途被删除，之后复原成最初版本，之前三处修复（单槽主将、setHeroCard 管线、去锁判断）全部丢失并再次崩溃，重做了一遍。每次动手前重读文件。
- **用户会删掉说明性注释**：常量表尾注释、函数头注释都被手动清掉过。Edit 的 old_string 带注释会匹配失败；写代码时注释要少，只在非显然处写。
- **16xxx 的多语言 id 不在 autocode/Language/CN/*.lua 里**，查文案要去编辑器组件 XML 的 `text=` 属性读。
- **组件「策划工程有、客户端包没有」**：用 `grep -c 组件名 GVGLeagueTeam_fui.bytes` 判断运行时包是否包含，不看文件修改时间。ComSoldierList 第一次查时导出和 fui.bytes 都没有，稍后才同步到。
- **层级导出要先重导**：UI 更版后 `.claude/fgui_hierarchy/` 是旧的话，页序和节点都会对不上。
- **`s_gvg_req_force_sim_info` 是局内接口**，传的是实体 id，不要拿来当局外详情用；局外用 `s_gvg_req_force_detail`。
- **选曲卡片列表不能用虚拟列表**（2026-12-15 改）：卡片 groupTroopCard 的 gearXY(State) 带 tween，虚拟列表滚动时回收复用条目，旧条目残留的「选中」高度会在重新绑定后动画落下，表现为未选中的卡先浮起再落下。现为 `listTroops:setItemRenderer(self.pickerCardRenderer, self)` + `setItemsNum`，非虚拟列表滚动不回收，引擎非虚拟分支同样会对每个子项调渲染函数。Lua 封装没有齿轮动画开关，把 setControllerIndex 提前也压不住动画。
- **手滑 `self:_comPicker`**：写成冒号后语法合法，语法检查发现不了，运行时才崩。
- **需求文档** `.claude/requirements/K-跨服GVG联赛.md` 有字段语义（ownerId 原主 / agentId 使用者 / isTrusted）和名额示例。

## 已知问题（已重读代码核实的事实）

- 详情弹窗里 iconFood、iconSoldier 两个图标节点没有被代码赋值，显示 UI 默认状态；预备兵、可补给士兵两个数值没有赋值。用户决定由 UI 隐藏，Lua 不接。
- 详情弹窗和获取池右侧在详情回包前武将列表为空（刻意留空，不画半套）。
- 详情里的宝石不显示（转换函数没传 gemList）。
- `toTroopHeroInfo` 在 GVGTroopsDetail.lua 与 GVGCommissionPool.lua 各有一份相同实现。
- GVGPreparation.lua 的 getBtnConf 里还留着 `-- TODO: btnAllowSoldierChange 操控者可更换兵种开关` 注释；用户已决定 GVG 不做该开关。
- 更换兵种后只重拉 my_agent_force。若玩家能领回自己投放的部曲并给它换兵种，该部曲在选曲浮层卡片上的兵种图标与名字会保持旧值，直到下次打开交换页或发生交换类操作。

## 未从客户端代码确定的事实

- 池子列表（c_gvg_req_force）是否包含已被领取的部曲。
- 玩家能否领回自己投放的部曲（影响上一节最后一条是否可达）。
- 服务端是否为 my_force 里的已交换部曲填写 isTrusted（卡片「已放入交换池」显示、可获取次数公式、卡片可交换判定都依赖它）。

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s5/panel/gvg/{GVGPreparation,GVGCommissionPool,GVGTroopsDetail,gvgDataMgr,GVGFormation}.lua、s5/panel/Conf.lua |
| 协议 | s5/common/protocol/gvg_war/{s,c}_gvg_req_my_force / my_agent_force / my_trust_force / req_force / req_force_detail / switch_force_soldier.pto |
| 数据表 | s5/common/protocol/tbl/{gvg_lobby_force_info,gvg_lobby_hero_info,gvg_force_detail_info,fhero_sim_info,hero_skill_info}.tbl |
| 配置 | autocode/GVG/GVG_CN_1.lua（Const[5]/[18]） |
| 公共渲染 | s5/module/uifunclib.lua：setComTroopHero / setComHeroBaseInfo / setComPlayerIcon / setHeroCard / createPopComPanel |
| 玩家资料缓存 | base/module/gameplayCacheLibrary.lua、gameplayCacheDataMgr.lua |
| 先例 | s5/panel/unionFightTeam/{TeamPanel,TeamTroopList,TeamTroopsDetail,TeamCanGet}.lua |
| 引擎源码 | Assets/FairyGUI/Scripts/{UI/GButton.cs, UI/Gears/GearLook.cs, UI/Gears/GearDisplay2.cs, Event/EventDispatcher.cs, Event/EventBridge.cs} |
| 层级导出 | .claude/fgui_hierarchy/GVGLeagueTeam.md、UnionFightTeam.md、Common.md |

## 续接入口

- 先读本文件，再读 GVGPreparation.lua（交换页全部逻辑都在这一个文件）。
- 需求背景读 `.claude/requirements/K-跨服GVG联赛.md` 的「部曲交换」相关行；上一轮局外 UI 经验读 gvg_2026-11-24_lobby_ui_full.md。
- 本会话的改动都没有经过 AI 游戏内验证，新会话第一步适合让用户先跑一遍再按现象排查。
