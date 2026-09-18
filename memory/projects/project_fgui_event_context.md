# FGUI 事件系统 EventContext (全赛季通用)

> FGUI 触摸/点击事件的核心机制。所有 UI 交互（按钮、卡片、拖拽、富文本点击）都走这套。机制在 base 层 `base/module/node/fguiNode/`，全赛季共享。

## 一句话

事件回调收到的 `context` 是 FGUI **C# 原生 `EventContext` 对象**（不是 Lua 表）。`CaptureTouch`/`StopPropagation` 是它的 C# 方法，经 xLua 桥接。Lua 侧只负责注册回调，方法本体在 FairyGUI-unity 库的 `EventContext.cs`。

## context 从哪来（完整调用链）

```
玩家手指按下 → Unity 输入
FGUI C# InputProcessor 按命中规则找第一个 touchable 且含点击点的 GObject
  → new EventContext（position / sender / inputEvent）
  → 派发 GObject.onTouchBegin 等 EventListener
  → xLua/SLua 桥接 → Lua 回调 function(context)
```

## Lua 注册 API（base.lua:89-135）

| Lua 方法 | 实际事件 | 备注 |
|----------|---------|------|
| `setTouchBeginFunc` | onTouchBegin | 按下 |
| `setTouchMoveFunc` | onTouchMove | 移动 |
| `setTouchEndFunc` | onTouchEnd | 抬起 |
| `setTouchUpFunc` | **onClick** | ⚠️ 名字像 touchEnd，实际是 click！base.lua:106 `onClick:Set` |
| `setMuteTouchUpFunc` | onClick | 不带触音包装 |
| `addTouchBeginFunc` / `addTouchUpFunc` 等 | 同上 | `:Add` 追加而非 `:Set` 覆盖 |

底层都是 `self._rootUd.onXxx:Set(func)` 或 `:Add(func)`，`_rootUd` = 原生 C# GObject userdata。

## EventContext 常用成员

| 成员 | 用途 |
|------|------|
| `context.inputEvent.position` | 触摸屏幕坐标（读它再 globalToLocal） |
| `context.sender` | 触发事件的节点 |
| `context.data` | 事件附带数据 |
| `context:StopPropagation()` | 停止冒泡 |
| `context:CaptureTouch()` | 锁定触摸序列 |
| `context:preventDefault()` | 取消默认行为 |

## 三个核心概念

### 1. 冒泡（bubbling）
FGUI 节点是 DOM 式树形结构。事件从被点子节点逐层往父节点上报直到根。`StopPropagation()` 在当前层掐断，常用于"子按钮点了别连累父容器"。

### 2. 三阶段事件
一次点击 = `onTouchBegin → onTouchEnd → onClick` 一串，**三者独立、各自冒泡**。StopPropagation 只挡当前那一个事件，要全拦得每个阶段都调。
- 特例：富文本的 `onClickLink` 是独立事件，与 onClick 各自冒泡（详见 [project_richtext_link_tip](../projects/project_richtext_link_tip.md)）

### 3. 触摸捕获（CaptureTouch）
拖拽基础。正常 move/end 发给"手指当前位置的节点"；拖拽时手指滑出源节点会丢事件。`CaptureTouch()` 在 **onTouchBegin** 调用，把后续整段 move/end 锁回按下时的节点。
- ⚠️ CaptureTouch **不阻止 onClick/onClickLink 触发**（它管的是原始触摸序列，不是合成点击）

## CaptureTouch vs StopPropagation

| | StopPropagation | CaptureTouch |
|---|---|---|
| 管 | 冒泡方向（往上冒不冒） | 触摸归属（后续跟谁） |
| 解决 | 子处理后别打扰父 | 拖拽锁回源 |
| 影响 | 只当前事件 | 后续所有 move/end |
| 时机 | 任意事件 | 必须 onTouchBegin |

## 典型模式

**拖拽（如编队卡换位）**：onTouchBegin 里 `CaptureTouch()` + 记起点 → onTouchMove 走拖拽逻辑 → onTouchEnd 收尾。
**子按钮独立点击**：子节点 `setTouchUpFunc`(=onClick) 第一行 `StopPropagation()`，防冒泡到父容器触发其点击逻辑。

## 相关会话

- [fgui_event_context_2026-08-12_capture_stoppropagation](../sessions/fgui_event_context_2026-08-12_capture_stoppropagation.md) — EventContext 本质 + 完整调用链 + CaptureTouch/StopPropagation 原理详解（纯研究无改动）

## 关联项目

- [project_richtext_link_tip](../projects/project_richtext_link_tip.md) — 富文本 onClickLink、comCard/rangeTouch 命中拦截（应用层）
- [project_fgui_package](../projects/project_fgui_package.md) — FGUI 包/资源框架
