# 富文本 link 点击弹 tip 系统 (全赛季通用)

> 机制在 base 层（GRichTextField/GComponent），所有赛季共享。任何"富文本里某些字带下划线、点击弹说明/跳转"的需求都走这套。
> 具体改动细节见会话 [richtext_link_tip_2026-08-05_xiaohun_click_tip](../sessions/richtext_link_tip_2026-08-05_xiaohun_click_tip.md)。

## 一句话

富文本字符串里用 `[url={f=功能号,...}]词[/url]` 包裹 → 富文本节点 `getWidgetChild` 时自动注册点击回调 → 点这个词按 `f` 查 `FUNC_TBL` 执行（f=2 弹普通描述 tip）。

## 配表语法（策划写）

```
[url={f=2,语言ID,宽度,是否挂父节点,bDown}][color=#e0b866]词[/color][/url] %s
```
- `f`：功能号，见下表
- `f=2` 的参数：语言ID（tip内容）、宽度、isAttachParent、bDown（true往下弹/nil往上）
- `[color=]`：显示样式；富文本 link 默认带下划线
- 位置 x/y 由代码算（FUNC_TBL[2] 基于被点节点+点击位置+屏幕边界），策划配不了坐标

## FUNC_TBL 功能号（GRichTextField.lua:17，程序写死）

| f | 行为 | 函数 |
|---|------|------|
| 1 | 打开问答 url | FUNCLIB.openQuestionUrl |
| **2** | **弹 TIPS_NORMAL_DETAIL 普通描述** | TIPS_NORMAL_DETAIL.create（最常用） |
| 3 | 打开外部链接 | Application.OpenURL |
| 4/5 | 弹 STRATEGY_DETAIL 策略详情 | STRATEGY_DETAIL.create |
| 6 | 跳世界坐标 | JUMP_LIB.jump |

## 核心 API

- `registClickLinkCommonFunc()` — 注册 onClickLink 走 FUNC_TBL（GRichTextField.lua:81）
- ⚠️ **不用手动调**：`getWidgetChild` 对 RichText 自动注册（GComponent.lua:40-42）。第一次 getWidgetChild 富文本子节点就自动能弹 tip
- `setClickLinkFunc(func)` — 裸 onClickLink（不走 FUNC_TBL，自定义用）
- `setLinkUnderLine(bool)` — link 下划线开关（默认 true，通常多余）

## FGUI 触摸事件速查（易踩坑）

> 底层 EventContext 本质 / 完整调用链 / CaptureTouch vs StopPropagation 原理见 [project_fgui_event_context](project_fgui_event_context.md)。本节是富文本场景下的速查。

| API | 实际事件 | 注意 |
|-----|---------|------|
| `setTouchBeginFunc` | onTouchBegin | 按下 |
| `setTouchEndFunc` | onTouchEnd | 抬起 |
| `setTouchUpFunc` | **onClick** | 名字像 touchEnd，实际是 click！ |
| onClickLink | 富文本专属 | 点 [url=] 才触发，与 onClick 独立各自冒泡 |

要点：
- 一次点击 = onTouchBegin→onTouchEnd→onClick 一串
- **onClickLink 和 onClick 是两个独立事件**，StopPropagation 只挡本事件
- `CaptureTouch()` 在 onTouchBegin 捕获整个触摸序列，但不阻止 onClickLink 触发
- TextField 不支持部分文字下划线/点击，必须 RichTextField；`ubb="true"` 不是富文本

## 三种典型场景

### A. 富文本下划线词弹普通描述 tip（最简）
FGUI 节点是 RichTextField + 配表 `[url={f=2,...}]` → getWidgetChild 自动注册 → 完事，无需手动 Lua

### B. 富文本在带 CaptureTouch 的父容器内（comCard 整卡点击跳转）
父容器 onClick 会跳转，需手动拦冒泡（弹 tip 靠自动注册）：
```lua
node:setTextById(...)
node:setTouchBeginFunc(function(c) c:StopPropagation() end)  -- 防父级 CaptureTouch
node:setTouchUpFunc(function(c) c:StopPropagation() end)     -- 防父级 onClick 跳转
```

### C. 富文本点不到（排查）
查 FGUI 层级：有没有 rangeTouch/Graph 等 touchable 覆盖层挡在富文本上面。
- 有 → **命中层面拦截，StopPropagation 无效**，须 FGUI 调层级（把富文本/可点击入口提到覆盖层之上）
- 经典案例：s8 部署卡 ComDeployHeroCard 的 rangeTouch（SetTroops.md:724）压住 comCard 内的 n220

## comCard vs rangeTouch（同 TroopEdit 两套卡）

| | 编队槽位卡 comCard | 部署列表卡 ComDeployHeroCard |
|---|---|---|
| FGUI 有 rangeTouch | 无，comCard 本身可点 | 有（Graph，在 comCard 之上） |
| 富文本能点 | 能 | 不能（被 rangeTouch 挡） |
| rangeTouch 为何存在 | — | 显示/交互分离、精确区域、稳定拖拽源、避开 btnDetail |

## 相关会话

- [richtext_link_tip_2026-08-05_xiaohun_click_tip](../sessions/richtext_link_tip_2026-08-05_xiaohun_click_tip.md) — 骁魂倒计时点击弹描述 + FGUI 触摸事件机制全解 + comCard/rangeTouch 命中拦截
