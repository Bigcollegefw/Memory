---
project: gvg
date: 2026-11-26 ~ 2026-12-15
seasons: 仅 s5（分支 2026_09_24_gvg，用户自行合并其他赛季）
description: GVG 编队页从旧 GVGLeagueFormation 迁到新 UI GVGLeagueTeam/SetTroopsNew（乌巢 SetTroopsNew 的拷贝），按 WuChaoTroopEdit 1:1 移植交互层 + 数据层接 my_force/save_force；含 FGUI 悬空引用排查、专精切换面板、属性账本与 HeroCamp 预览原理
related_projects:
  - project_gvg
  - project_fgui_package
  - project_troop_attr
  - project_hero
---

# GVG 编队页迁移 SetTroopsNew (仅 s5) - 乌巢编队 1:1 复刻

## 本次任务
把 GVG 编队页换到策划新拷的 `GVGLeagueTeam/SetTroopsNew`，交互层照乌巢 `WuChaoTroopEdit.lua` 1:1 搬（拖拽上下阵/槽位互换/浮层撤下/筛选/过渡/特效/3D 兵种模型），数据层换成 GVG 的 `my_force` + `s_gvg_save_force`。

**验证状态（事实）**：所有改动 AI 只做了 Lua 5.1 `loadfile` 语法检查 + 静态核对（节点名对照层级导出、方法定义、残留引用 grep），**没有在游戏内运行过**。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | s5/panel/Conf.lua:1246 | `GVG_FORMATION` 的 comName `GVGLeagueFormation` → `SetTroopsNew`（packName 仍是 GVGLeagueTeam） |
| 整体替换 | s5/panel/gvg/GVGFormation.lua（现 2027 行） | 旧 930 行自研版 → 乌巢拷贝 + 数据层适配 + 内置 proxy + 专精切换面板 |

入口（调用方未改，零参数或 `{tpos=}`）：GVGHomePage.lua:442/454、GVGTeamPage.lua:844（无参）、GVGPreparation.lua:448（`{tpos = info.fidx}` 定位页签）。`InitFunc(args)` 里 `self:setCurTPos(args and args.tpos)`。旧组件 `GVGLeagueFormation`(e2100b) 已无代码引用，但仍在 FGUI 包内。

## GVGFormation.lua 结构（当前代码）
```
顶部 local：MAX_FORCE_NUM=5 / getDataMgr / getCorrectSoldierLvBySCategory(满级) / getCorrectSoldierTypeBySCategory
          / getForceInfoByFidx(my_force 单队→{heroTbl,sCategory}) / isTroopHasHero / getTroopFirstValidHero / getForceMainHeroName
local clsProxy（文件内，MISC.clsObj）  ← 视图模型，接口对齐乌巢 WUCHAO_TEDIT_PROXY
clsPanel: InitFunc / ReleaseFunc / regEvents / setCurTPos… / tryDoConfirm / initPanel / updatePanel
          拖拽两套 move context / updateComHeroCard / 选将列表+筛选排序 / updateHeroInfo
          SKIND_BTN + updateListChaengeSoldier(专精面板) / upsinfos_soldierType / initSoldierInfo / updateSoldierInfo
          updateAttrInfo / updateCampEffect
```

## 关键决策
### proxy 放文件内做 local class，不建独立文件
- **选了**: `local clsProxy = MISC.clsObj:Inherit()` 写在 GVGFormation.lua 里
- **原因**: 乌巢 `WUCHAO_TEDIT_PROXY` 全项目唯一消费者是 WuChaoTroopEdit.lua:22，独立文件只是结构习惯；GVG proxy 很薄（直接读 `getForceInfoByFidx`，不用 sCategory 深拷贝目标态）；少动 global.lua（注册顺序坑）
- **没选**: 新建 `panel/gvg/troopEditProxy.lua` + 注册 `GVG_TEDIT_PROXY`（只在与乌巢结构镜像时才值得）
- **接口契约**（TROOP_BUFF 弹窗经 create 参数拿 proxy，只调这几个）：`getAttrInfoTbl / getHeroType / getPos / getName / getIsWuChaoProxy`

### 数据源只吃 my_force；isTrusted 队不做只读拦截
- **选了**: 全部页签数据来自 `GVG_DATA.getInst():getMyForceList()`（`c_gvg_req_my_force(forceList, locked)`），`isTrusted` 不参与任何判定
- **原因**: 用户定案"agent/trust 列表归 GVGPreparation，编队页只显示 my_force"
- **没选**: 老版用 `ownerId ~= getUserId()` 推断托管做只读
- 注：另一会话实测 my_force **含**已投放进交换池的队（isTrusted=true，仍 5 条），见 session gvg_2026-12-02_commission_exchange_ui

### 保存链：单队整发，不加"切兵种协议"
- `trySendData()`：有主将 → `s_gvg_save_force({ {fidx, heroList={{k=heroType,v=fpos}}, soldierType} })`；**主将位为空 → `s_dismiss_gvg_force({tpos})`**（乌巢"heroList 发空=服务端删队"语义的 GVG 对应）
- 撤主将的确认弹窗沿用乌巢 36233（`tryDoConfirm` 的无主将分支）；主将位规则与乌巢一致（允许撤，确认后该队解散）
- **没选**新协议：乌巢也没有切兵种协议，就是复用编辑协议整队重发；gvgDataMgr 已把 `c_gvg_save_force / c_dismiss_gvg_force / c_sync_gvg_force` 收进 `FORCE_SELF_PTOS`（gvgDataMgr.lua:122），回执自动重拉 my_force → `OnGvgDataChanged` → 页面 `updatePanel()` → `setCurTPos()` → proxy 重置成服务端状态，等价乌巢 `OnWuChaoUpdateTroopInfo → updatePanel` 闭环
- 一键同步：`btnSetAll` → CONFIRM 37187 → `s_sync_gvg_force()`

### 锁定态
- `vertifyEditMode() = not getDataMgr():isMyForceLocked()`（乌巢留的空钩子）；拖拽/编辑/预览的入口都先过它
- GVG 槽位无营地等级锁：`isTPosInLock` 恒 false，槽位无 LOCK 态（`CardStage` 只有 ON_TROOP/UN_TROOP），删掉乌巢的 `isSlotInLock / isFPosUnlock` 分支、24563 解锁弹窗、`JUMP_LIB` 跳主城、36457 页签 tip

### 兵力 = 上阵将数 × GVG Const[18]
- `clsProxy:getMaxSoldierCnt(target)`：每有一个 `heroType > 0` 的槽位累加 `getLeagueConst(18)`（=8000，"携带部队数量"）
- `DATA_GVG_MOD.getValueByKey(season, key)` 返回 `Value1 or Value2 or Value3 or Value4`
- 对照：乌巢 = 将数 × Act1013 Const[57]=5000（与等级无关，按等级算的那行被注释）；文档"19650/19650"两头都对不上，是原型示意值
- 页签固定 5 = GVG Const[5]"每名玩家可带入部队数"

### 兵种等级 = 满级
- `getCorrectSoldierLvBySCategory`：`DATA_SOLDIER.getSCategoryKind` + `FUNCLIB.getSoldierMaxLvBySKind`（乌巢 wuchaoLibrary.lua:1335 同款覆写），`math.max(lv, 1)`
- 配套：两处 `getAttrInfoTbl` flags `useSoldierMaxLvAdd=true, techUseMaxLv=true, troopBaseSCnt=0, noCityAdd, noDressBuff, noAffair`（与乌巢完全相同）
- 中途曾按"玩家实际等级"改过一版，用户 11-30 改回满级

### 专精切换面板（ChangeSoldier）照主编队，不照乌巢
- **选了**: 点 `n695`(ButtonSoldier) 主体 → `ChangeSoldier=1` + 按当前系 `callTouchUpFunc` 定位 tab + 音效 10430；三系 tab `btnFoot/btnArrow/btnRider` → `updateListChaengeSoldier`；点选只暂存 `sCategory` + `n729` 显示 `getSoldierTalents`；`btnEditChangeSoldier` → `trySendData()` + 关面板；`btnClose` / `rangeFilterClose1` → 关面板并还原 `_openSCategory`（只还原兵种，不动英雄编辑态）
- **原因**: 乌巢只有传统三系箭头循环（`btnNext/btnBack` + `getNextSKind/getPrevSKind`，已删）；GVG 每系有专精，需主编队式面板；协议仍是 `s_gvg_save_force`，带对应 `soldierType`
- **满级口径的连带**：每系 3 项中 2 个专精 `lock=0` 可点，基础兵种 `lock=1`（置灰"普通兵种无法使用"），与主编队规则一致
- **没选**: 点选即发协议（用户定主编队同款：保存按钮才发）；`btnDetail` 不绑（满级无升级语境，用户定案）
- 列表项来源 `SOLDIER_LIB.getSoliderList(赛季, 系)` 返回 category 列表（降序）；`DATA_SOLDIER.GetContent("Category")[category].Gear > 0` = 专精；sType = `getSTypeByCategoryAndSLv(category, 专精 and max(lv, CONST.UNLOCK_SP_LV=3) or lv)`
- 主城特有拦截一律不带：操练 36741 / 托管 36596 / 兵力来源 37869 / 驻防兵种 25086
- 参考实现：s5/panel/troop/TroopEdit.lua `updateListChaengeSoldier`(2421) / `upsinfos_soldierType_special`(2494) / `initSoldierInfo`(2813)

### Location = 14（跨服联赛），txtTroop = "xx部曲"
- 卡片 `Location` 两处写 `tpos and 14 or 0`；`txtTroop` = `LANGUAGE.getStringById(35305, 主将名)`，主将名取 `getForceMainHeroName`（当前队读编辑态 proxy，其他队读服务端；无主将置空）
- 顶部队名 `txtName/txtTroopsNum` = proxy `getTroopName()`：有将 33371「%s队」(主将名)，无将 `TROOP_EDIT_LIB.DEFAULT_TROOP_NAME[tpos]`（6194~6198）
- 过程：先用 8（乌巢之战）占位 → 11-30 策划在 `Common/Card_l` 的 Location 控制器末尾加态后切 14
- **没选**: 硬编码 `string.format("%s部曲")`；`txtLocation:setText` 覆盖齿轮文案

### getIsWuChaoProxy 返回 true
- **选了**: `return true`
- **原因**: TroopBuff 用它切"假部队"布局：true = 剔除内政加成、兵力明细不读主城军营拆解、总计只累加全局来源而武将单列；false 分支会读 `BTYPE_AREA_ARMY` 军营等级显示兵力拆解，对 GVG 不对

## 可复用模式
### "拷贝乌巢页面换数据源"的移植路线
1. 整文件拷贝 → grep `WUCHAO`（约 40 处）逐个替换：协议 → GVG 协议；`WUCHAO_LIB.getXxx` → 本地 helper；事件 `OnWuChaoEvent.OnWuChaoUpdateTroopInfo` → `OnGvgEvent.OnGvgDataChanged`（保留 `HeroDataChange`）
2. 把协议数据转成乌巢 proxy 的形状 `{heroTbl={HERO_FIGHT_ID/VID1/VID2→heroType}, sCategory}`（`getForceInfoByFidx`：`heroList[].pos` 与 `IDX_2_POS` 同一套编号；`soldierType` → `DATA_SOLDIER.getSoldierCategory`）
3. 交互层（两套 move context / 高亮 / 撤下遮罩 / `open` 过渡 / 10393 特效 / 10475·10476 音效 / 筛选排序 / 3D 模型 `createTroopSoldierScene`）零改动
4. `TROOP_DATA_TROOP.IDX_2_POS` = `TROOP_EDIT_PROXY.IDX_2_POS` 同源；`TROOP_DATA_MGR.MAX_FORCE_CNT`=3 不用改
5. 用 `/d/Lua/lua5.1/lua -e "loadfile(...)"` 做语法校验（本机有 Lua 5.1）

### 页面间跳转定位页签
`PANEL.create(nil, "GVG_FORMATION", {tpos = fidx})` → `InitFunc(args)` → `setCurTPos(args.tpos)`（proxy:setPos 时读服务端态）。

## 注意事项
- **GearDisplay 与对象自身 visible 是两层独立开关**：齿轮只走 `CheckGearDisplay → _internalVisible → ChildStateChanged`（加/离渲染列表）；XML `visible="false"` 会读进 `GObject._visible`（GObject.cs Setup_BeforeAdd 尾部），`displayObject.visible = internalVisible2 = _visible && group`。**XML 默认隐藏的节点，齿轮设对了也不显示，必须 Lua 显式 `setVisible(true)`**。案例：ButtonSoldier 的 `n16`（切换小图标）要 `n16:setVisible(true)` + `setControllerIndex("Hide", 1)`，主编队同款（TroopEdit upsinfos_soldierType_special）
- **控制器页 id ≠ 运行时下标**：XML `pages="1,是,0,否"` → index 0=是、1=否；齿轮 `pages="0"` 填的是页 id。ButtonSoldier 的 `Hide` 默认 `homePageType=0` → 停 index 0（是=隐藏）；`showBtn=0` 隐藏箭头组
- **乌巢页签切换/回包会静默丢弃当前队未保存改动**（`setCurTPos` → proxy 重读服务端态），GVG 复刻同款行为；编队中收到 save/sync 回包也会整体重建
- **`noSeason` flag 在 `getAttrInfoTbl` 里没被读取**，乌巢传了也是摆设
- `proxyObjName` 在 TroopBuff.lua 是未定义全局（恒 nil），`getName()` 返回任意非空即可
- **编辑互撞**：用户会同步手改同一文件（加 `Hide=1`、删注释、`InitFunc` 加 args、移除我加的覆写），每次 Edit 前 grep 现状，旧注释被删会导致 old_string 匹配失败
- autocode 在 `Assets/StreamingAssets/script/autocode/`（全局共享，不在 s5 下）；语言表 `autocode/Language/CN/<N>.lua`（分片，`[id]={Txt=...}`）；`getStringById` 在 base/module/language/language.lua
- 需求文档 `.claude/requirements/K-跨服GVG联赛.md` 161 行：编队页沿用局外编队、保存后兵力拉满、「自动同步阵容」飘字

## 已知问题（已核实事实，是否处理属项目决策）
- HeroCamp 预览的两处调用（GVGFormation.lua:1151 槽位卡点击、:1593 选将卡 btnDetail）沿用乌巢的拦截提示语 24937「乌巢活动内武将数据固定，无法进行此项操作」；通用提示语是 36098「武将预览中，无法点击」
- 若某队服务端存的是基础兵种 sType，打开专精面板时没有自动选中项、`n729` 描述不填：`traverseChilds` 里命中当前 sType 才 `callTouchUpFunc`，而基础项 `lock=1` 在回调首行 return
- TroopBuff 兵力栏"每将一行"显示 `grade×100`（`getAttrInfoTbl` 填的按武将拆分表 `heroAttrAddTbl[SCNT][LEVEL][fpos]`，DATA_HERO_UP Const[6]=100/级），而汇总账被 proxy 覆写成 `Const[18]×将数`；两处口径不同（乌巢恰好自洽：服务端固定下发 grade=50）
- 旧组件 `GVGLeagueFormation`(e2100b) 及 `GVGFormationHeroOption/HeroSlot/Attribute`(g28004~g28006) 仍在 GVGLeagueTeam 包内，已无代码引用

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s5/panel/gvg/GVGFormation.lua、s5/panel/Conf.lua:1246 |
| 参照（交互层来源） | s5/panel/wuchao/WuChaoTroopEdit.lua、s5/panel/wuchao/troopEditProxy.lua |
| 参照（专精面板） | s5/panel/troop/TroopEdit.lua:2416-2542, 2813-2850 |
| 数据层 | s5/panel/gvg/gvgDataMgr.lua（getMyForceList / isMyForceLocked / getLeagueConst / FORCE_SELF_PTOS:122） |
| 属性公式 | s5/module/troop/troopEditLibrary.lua（getAttrInfoTbl:150）、s5/panel/troop/TroopBuff.lua |
| FGUI 组件 | GVGLeagueTeam/SetTroopsNew(rxsdtdbu8l) 及其 24 个依赖 a1300001~a1300024；Common/Card_l(hlyj66) Location 控制器；Common/ComChangeSoliderCard(n9ratdbu4j) |
| 协议 | s5/common/protocol/gvg_war/{s,c}_gvg_req_my_force、s_gvg_save_force / c_gvg_save_force、s_dismiss_gvg_force / c_dismiss_gvg_force、s_sync_gvg_force / c_sync_gvg_force |
| 数据表 | s5/common/protocol/tbl/gvg_lobby_force_info.tbl、gvg_lobby_hero_info.tbl、gvg_save_force_info.tbl；autocode/GVG/GVG_CN_1.lua Const[5][18] |
| 入口 | s5/panel/gvg/GVGHomePage.lua:442/454、GVGTeamPage.lua:844、GVGPreparation.lua:448 |
| 策划工程 | D:\y11\designer\branch\2026_09_24_gvg\FGUIProject\assets\GVGLeagueTeam\（SVN 根 D:\y11\designer） |
