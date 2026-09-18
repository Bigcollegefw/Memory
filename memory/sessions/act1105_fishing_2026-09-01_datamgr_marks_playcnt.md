---
project: act1105_fishing
date: 2026-09-01
seasons: 仅 s9 (base 注册文件跨赛季; s8 过时同源版未同步, 按钮互换/天数/单位等 bug 在 s8 仍存在)
description: Act1105DataMgr 全局数据层从零建立；图鉴 NEW/结算三标记/weight×100 归一/鱼饵改每日次数(playCnt)协议改名全链；Panel getPanel 查不到 SUB_COM 与活动天数自然日两个根因修复
related_projects:
  - project_act1105_fishing
  - project_ui_panel_pattern
  - project_fgui_package
---

# 钓鱼 Act1105 (s9) - DataMgr 体系 + NEW/结算标记 + 次数改造 + 多个根因修复

## 本次任务

一次大改会话：图鉴 fishInfo c1 控制器修复 → 新建全局 DataMgr（NEW 标记/结算三标记的数据底座）→ FisherySelect 按钮互换 bug → `PANEL.getPanel` 查不到 SUB_COM 导致活动天数恒 1 的根因修复 → 天数算法改自然日 → ComMenu 渔场鱼列表 → weight ×100 定点数归一（含 nil 崩溃修复）→ 鱼饵道具废弃改每日次数（协议改名 c_req_fish_info + playCnt）。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 新建 | `s9/panel/activity/act1105/Act1105DataMgr.lua` | 全局 DataMgr：图鉴数据缓存 + seen/known/based 三态存档 + playCnt 缓存 |
| 注册 | `s9/module/global.lua:770` | `{ modName = "ACT_1105_DATA_MGR", fileName = "panel/activity/act1105/Act1105DataMgr.lua", lazy = true }` |
| 注册 | `base/module/data/globalMgr.lua` | TYPE 枚举末尾 `"ACT_1105_DATA"` + TYPE_CONF 条目（均 append-only） |
| 改 | `Act1105.lua:8` | 主面板 InitFunc `getInst():reqData()` 进活动预拉 |
| 改 | `Act1105Book.lua` | c1 稀有度(196) / isNew+markSeen 点击清(171-183) / weight÷100 副本(70) / 栖息水域 fisheryList 反查(33-34,217-224,191-194) |
| 改 | `Act1105Settle.lua` | 结算三标记(28-36) + weight÷100(:14, 早退后!) + n78 次数(8-12) + updatePlayCnt |
| 改 | `Act1105Fishery.lua` | btnTask/btnBook 绑定互换修复 / 天数 TIME_UTILS.getDiffDay(:49-54) / 删鱼饵(BAIT_CONST_KEY/updateBaitCnt/onItemChange) / updatePlayCnt n287(:40-46) |
| 改 | `Act1105Menu.lua` | InitFunc 渔场鱼列表(已解锁显名/未解锁？？？) + fisheryName + n30 close 按钮 + btnExit reqData |
| 改 | `Act1105Task.lua:11-19` | 协议改名 c/s_req_fish_info；`updatePanel(playCnt, taskList)` 参数顺移 |
| 改 | `s9/module/redpoint/modules/activity/act1105.lua:13` | 协议改名 + 回调签名 `(playCnt, taskList)` |

## 关键决策

### NEW 标记数据来源：客户端本地 diff
- **选了**: SAVE_DATA 本地存档（`act1105_book` 文件, key=`<userId>_view`, 值 `{seen, known, based}` 三态表）
- **原因**: 不改服务端，当天可完成；活动短期，换设备丢状态影响可控
- **没选**: 服务端在 colloctionList 加 isNew 字段（要排期）；会话内存（重启即丢）
- 语义: `seen`=图鉴点开看过（NEW = 已解锁 && not seen）；`known`=已知解锁（结算"新发现"判重）；`based`=首次基线标记
- **based 不能靠"存档非空"判断**: 换设备老玩家若 `onSettled` 先写档（结算先于首次图鉴回包），基线永不执行 → 全屏 NEW。based 持久化后基线把 `服务端已解锁 ∪ 现有known` 全记 seen+known

### weight 服务端 ×100 定点数 → 三入口归一
- 服务端不传小数（协议层定点数惯例），Fishs 配置 maxWeight=0.8 是真实 kg。79 直接进公式 → 评分 Score×99.75 爆炸、珍稀判定恒真
- **入口归一**: DataMgr.onSyncCollection / Book.updatePanel 构建**副本**时 `weight/100`；Settle.InitFunc 在 nil 早退**之后** `weight = weight / 100`
- **不能改 pto 原表**: c_req_collection_info 被 DataMgr+Book 双监听收到**同一个 table 实例**，doHook 用 `pairs(table.keys())` 遍历监听者**顺序无保证**，两边都原地除会随机除 1 次或 2 次
- 哨兵 `INVALID_WEIGHT=-1` 在 Game:41 用原值判断，Settle 只收合法值

### 鱼饵道具 → 每日次数 (playCnt)
- 服务端废弃鱼饵道具(Const[23]/3381)，`s_start_fish` 改扣每日次数；协议 `c/s_req_fish_task_info` 改名 `c/s_req_fish_info`，载荷 `{playCnt, taskList}`（**playCnt 是第一参**，面板回调签名要顺移）
- playCnt 语义 = **今日剩余次数**，直接显示
- 架构: DataMgr 唯一缓存源(`_playCnt`/`getPlayCnt()`) + Fishery/Settle 各自监听 `c_req_fish_info` 刷新 UI（回包多播）
- **三个重拉点**: 进 Fishery(InitFunc) / 每次结算弹出(Settle InitFunc, 本局消耗几十 ms 内刷准) / 菜单退出垂钓(Menu.btnExit——此路不弹 Settle 无其他刷新点)

### 结算三标记判断顺序（顺序敏感）
```
getRecord(旧值) → isNewUnlock → bNewWeight(weight>旧weight, 首钓不标) → isRareFish → onSettled(最后! 会抬缓存最重+并 known)
```
onSettled 本地更新缓存 → 同鱼再钓不重复标"新发现/突破"；Menu 渔场列表当场能查到本局新鱼

### 活动天序号 = 自然日
- **选了**: `TIME_UTILS.getDiffDay(startTime, now) + 1`（[timeUtils.lua:122](../../../../../Assets/StreamingAssets/script/base/module/time/timeUtils.lua)，同 ActLib.getCurActIdx 口径）
- **原因**: 活动开启日 0 点为第 1 天起点，每过一个 0 点 +1。23 点开的活动玩到次日凌晨 1 点，24h 滚动算第 1 天 ❌、自然日第 2 天 ✓（服务端口径也是自然日）
- **没选**: `(now-startTime)/86400+1` 24h 滚动窗（不跨 0 点边界）

### startTime 获取：ACT_LIB 数据层而非面板链
- **坑**: `PANEL.getPanel("ACT_1105")` 恒 nil——ACT_1105 主面板是 **SUB_COM**（挂 Activity 聚合面板 `_subComPanelCache`），SUB_COM 基类 `__init__` **不写 panelCache**（顶层面板 base.lua:66 才写）。原代码 `mainPanel and _startTime or 当前时间` 恒走 fallback → 天数恒 1
- **修法**: `ACT_LIB.getOpenActIdByActType(1105)` + `ACT_LIB.getActStartTime(actId)` 从 ACT_DATA_MGR 协议缓存取，不依赖 UI 生命周期；取不到返回 -1 命中 `<=0` 防御按第 1 天

## 可复用模式

### 全局 DataMgr 新建三触点（照 Act1011DataMgr 样板）
1. 文件放活动面板同目录 `Act1105DataMgr.lua`：`clsMgr = GLOBAL_MGR.clsMgrBase:Inherit()`，`__init__` 里 `_name` + `registerNetEvent` + `_loadSave`，**不自动 reqData**（限时活动，拉取时机由调用方定），文件尾 `getInst()` → `GLOBAL_MGR.getMgr(GLOBAL_MGR.TYPE.XXX)`
2. `s9/module/global.lua` 活动区加 `{ modName, fileName, lazy = true }`
3. `base/module/data/globalMgr.lua` TYPE 枚举**末尾**追加（枚举按序编号不可插中间）+ TYPE_CONF 加 `[TYPE.X] = function() return XXX.clsMgr end`
4. 同协议多监听追加式并存；**lazy 模块+注册改动必须完全重启客户端重登**才生效
5. 回调第一参是 mgr 实例: `function(self, data)`

### FGUI 控制器不自动联动
组件实例上的控制器必须 Lua 显式 `setControllerIndex`；齿轮(gear)只响应**同组件内**控制器。跨层驱动 = 拿到组件实例设它的控制器（如 fishInfo 的 c1 稀有度控制 db/btn 底框换图）

### List 嵌套在子组件内的 virtualize + 渲染
`self:getWidgetChild("fishInfo","fisheryList"):virtualize(self, { itemRenderer = ... })` 多参路径下钻；更新时 `setItemsNum(#list)`（虚拟列表，先 0 再设值强制重建）

### 协议改名的波及清单（改名时按此排查）
面板 registerNetEvent + 重拉调用 + DataMgr 监听/reqData + 红点模块监听 + 回调参数顺移（新参插在前面时所有监听者签名都要改）+ netpconf.lua 载荷结构名（fish_task_info 是数据结构名不是协议名，保留）

## 注意事项

- **Settle 的 `weight = weight / 100` 必须放在 `if not (bWin and fishId) then return end` 之后**——失败结算 Game 只传 `{ false }`，weight=nil，nil/100 直接报错（真实踩过）
- **编辑器默认控制器值不可依赖**：Settle 失败分支把 isNewFish/isNewWeight/isRare 显式置 0，否则失败结算显示出厂态标记
- **点击清 NEW 的 markSeen 要在 `if self._curSelFishId == info.id then return end` 早退之前**（进图鉴自动选中的第一条鱼没点过不算 seen）；且**仅已解锁鱼可 markSeen**（未解锁标 seen 会导致解锁那天不标 NEW）
- **getPanel 只对顶层面板有效**（FULL_SCREEN/WINDOW），SUB_COM 用父面板 `getSubComPanel(name)` 或数据层
- getDiffDay 用**客户端本地时区** 0 点，海外服需与服务端核对天边界口径
- 面板挂着过 0 点天序号不自动刷新（无定时器），重开面板恢复——极端场景
- n78/n287 同款结构（`cost[显示,隐藏]` + txtNum + n1 图标），显示时 `setControllerIndex("cost", 0)`
- 服务端耗尽次数时 s_start_fish 的拒绝行为未与客户端对齐（c_start_fish 监听无脑开 Game，服务端不回包则停在渔场无反馈）
- s8 过时同源版的按钮互换/天数算法/weight 单位等问题未同步（s8 是否上线此活动待确认）

## 关联文件

| 角色 | 路径 |
|------|------|
| DataMgr(新) | `Assets/StreamingAssets/script/s9/panel/activity/act1105/Act1105DataMgr.lua` |
| 样板 DataMgr | `Assets/StreamingAssets/script/s9/panel/activity/act1011/Act1011DataMgr.lua` |
| 注册 | `Assets/StreamingAssets/script/s9/module/global.lua:770` / `Assets/StreamingAssets/script/base/module/data/globalMgr.lua` |
| 面板基类 | `base/module/fairyGUI/panel/base.lua`(panelCache) / `subComPanel.lua`(无 panelCache) / `windowPanel.lua` / `fullScreenPanel.lua` |
| 协议 | `s9/common/protocol/activity/fishing/c_req_fish_info.pto` `{playCnt, taskList(fish_task_info)}` / `c_req_collection_info.pto` `{colloctionList, bookRwd}` |
| 存档 | `base/module/data/saveData.lua` saveKey/readKey（key 带 userId 前缀惯例见 s5 act1104） |
| 自然日工具 | `base/module/time/timeUtils.lua:122` getDiffDay |
| 红点 | `s9/module/redpoint/modules/activity/act1105.lua` |
| FGUI 层级 | `.claude/fgui_hierarchy/Act1105.md`（Settlement/ComMenu/ComFisheryName/ComFishSlot/ComFishName/fishInfo 段） |
