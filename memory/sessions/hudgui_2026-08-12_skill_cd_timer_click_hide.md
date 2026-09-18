---
project: hudgui
date: 2026-08-12
seasons: "s8（改动落地）；机制 s1~s9 通用"
description: 部队头顶技能cd图标——timer 改用 timerHandler 自动释放 + 选中态隐藏 cd 图标
related_projects:
  - project_hudgui
---

# 部队头顶技能cd图标 (s8 落地 / 机制 s1~s9 通用) - timer 改造 + 选中隐藏

## 本次任务
两件事：① 把 skill cd 的定时器从全局 `LUA_TIMER` 改成 hud 私有 `timerHandler`（随 hud release 自动清，消除手动释放代码）；② 选中部曲时把 cd 图标也隐藏（之前 onOwnerClick 只隐藏 hide/freeWar，漏了 cd）。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | s8/module/sceneUI/entityInfoIcon.lua | skill cd timer: LUA_TIMER→getTimerHander()；删 releaseSkillCdIcons×2 + clsUI:release 两行；onOwnerClick 加 _skillCdIcons 隐藏循环 |

## 关键决策

### 决策1：skill cd timer 改用 timerHandler（不保留全局 LUA_TIMER）
- **选了**: `self:getTimerHander():createFreTimer / removeTimer`
- **原因**: timerHandler 底层就是 `LUA_TIMER.callFre`（[timerHandler.lua:21](../../../../Assets/StreamingAssets/script/base/module/timerHandler.lua#L21)），行为完全等价；但 handler 随 hud release 自动清名下所有 timer，不需要手动 releaseSkillCdIcons 兜底，消除"独特"的手动释放代码。回调体不变（Lua 丢弃多余参数，原 `function()` 无参照旧）。
- **没选**: 保留 `LUA_TIMER.callFre/removeCall`（需手动 releaseSkillCdIcons 管；且单独 release hud 的路径 `tryReleaseFightIcon`/`enterDispatchMode` 漏调会泄漏全局 timer）
- **删除**: `releaseSkillCdIcons` 方法（troop+fight 各一个）+ `clsUI:release` 里两行调用（被 handler 自动清取代）

### 决策2：文件不拆分（entityInfoIcon.lua 4137行/8类）
- **选了**: 保持单文件
- **原因**: 内聚（一个实体 HUD 组合体，clsUI 是 facade 持有调度其它 hud）；大量 file-scope local 共享（SKILL_CD_ICON_CONF / STATE_ICON_CONFIG / getColorByRela 等）；上线跨赛季热路径，拆分风险>收益
- **没选**: 机械拆 8 文件（要抽公共模块 + require，强耦化）。真正的 smell 是 clsTroopInfoHud 与 clsFightIconHud 大量重复方法（updateSkillCdState/createSkillCdIcon/removeSkillCdIcon/updateBottomIcons/各 eff），抽公共 base 比拆文件有价值（本次未做）

## 可复用模式

### 两套 timer 系统（关键，跨赛季跨模块通用）
| | 全局 LUA_TIMER | getTimerHander()（timerHandler） |
|---|---|---|
| 定义 | base/module/time/luaTimer.lua | base/module/timerHandler.lua |
| API | callFre / callFreNow / callOnce / removeCall | createFreTimer / createFreNowTimer / createOnceTimer / removeTimer |
| 释放 | 必须手动 removeCall(id) | handler `release()` 时 removeAllTimer 自动清 |
| 底层 | LuaTimer.Add(C#) | **同一个** LuaTimer.Add（createFreTimer 内部调 LUA_TIMER.callFre） |

- **结论**：两者行为等价，优先用 timerHandler（自动释放）；用 LUA_TIMER 的地方必须确保有手动 removeCall 路径，否则泄漏。
- **dt 参数是假的**：interval>0 时 createFreTimer/callFre 回调的 dt 永远 nil（clsSluaTimer 调 `oci.func()` 不传参，luaTimer.lua:228），只有 interval=0 的 frameTimer 才传真 dt。别指望从这个 dt 拿帧间隔。

### hud 自动释放链路
```
clsUI:release → clsUIBase:release (hudBase.lua:122)
  ├─ self._timerHandler:release()              清 clsUI 自己的 timer
  └─ for ui in _hudUIs do ui:release() end     递归子 hud
       └─ clsHudBase:release (hudBase.lua:19)
            ├─ self._timerHandler:release()     ★清该 hud 名下所有 timer（含 cd timer）
            └─ self._temp:Dispose()             ★销毁所有 AddChild 的 widget（base/mask 等）
  (之后 _hudUIs=nil，hud 失去引用 → GC 回收 hud + lua table 字段)
```
- 子 hud timer 随 handler release 自动清；UI widget 随 `_temp:Dispose` 清；lua table（`_skillCdIcons` 等）随 hud GC。
- **唯一需手动管的是全局 LUA_TIMER**（不归 handler，clsHudBase:release 清不到）——这是当初 releaseSkillCdIcons 必须存在的根因。

### mask 可见性恢复用 `info.timer ~= nil`
- cd 图标 mask 可见性由 updateSkillCdState 的 state 决定：state=1(生效彩色) mask 隐藏 + timer=nil；state=2(冷却扫光) mask 显示 + timer≠nil。
- 所以 `info.timer ~= nil` ⇔ mask 应显示。选中隐藏后取消选中，用 `mask:setVisible(info.timer ~= nil)` 恢复，无需重新调 updateSkillCdState 或知道 skillType/imlType。

## 注意事项 / 已知问题

- **updateSkillCdState 链路无 relation 区分**（代码现状，非 bug）：`onSyncForceShowCdInfo`(force.lua:5643) → `updateSkillCdInfos`(5652) → `clsUI:updateSkillCdState` → 两个 hud，全程不判断敌我，只按 `SKILL_CD_ICON_CONF` 白名单（2430许褚 / 2026郭嘉 / 61025典韦专武）过滤 skillType。敌人是否显示 cd 取决于服务端 `c_sync_force_show_cd_info` 推送范围（客户端不可见），属产品/服务端决策。
- **选中期间新到 cd 会短暂显示**：`createSkillCdIcon`(593) 创建 base/mask 时不感知 `owner._bClick`，默认 visible。若选中态正好服务端推新 cd，会闪现；取消选中时 `onOwnerClick(false)` 会遍历 `_skillCdIcons` 正确恢复。低频边界，未额外处理。
- **s9 同构未改**：s9/module/sceneUI/entityInfoIcon.lua 有完全相同的旧代码（LUA_TIMER + onOwnerClick 未隐藏 cd），如需跨赛季一致需同步。s1~s7 未核实。
- **保留的 `LUA_TIMER.callOnce`(2276)**：clsFightIconHud:setIfDead 死亡特效延迟释放，一次性定时器触发后自清（luaTimer.lua:333），不属于 skill cd，正确保留。
- **手改笔误警示**：`getTimerHander` 是方法，必须 `getTimerHander()` 带括号才能拿到 handler。本次手改时 567 行漏了 `()`（写成 `self:getTimerHander:removeTimer`），运行时会报错。改这类调用注意括号。

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s8/module/sceneUI/entityInfoIcon.lua |
| 基类 | s8/module/sceneUI/hudBase.lua（clsHudBase/clsUIBase，释放链路） |
| timer 模块 | base/module/timerHandler.lua / base/module/time/luaTimer.lua |
| force 挂接 | s8/module/scene/entity/force.lua（onSyncForceShowCdInfo:5643 / updateSkillCdInfos:5652 / showName:555） |
| 工厂 | s8/module/uifunclib.lua（create2DComTroopPlayerName:1984） |