---
project: fgui_event_context
date: 2026-08-12
seasons: s1~s9 + s1001 通用（机制在 base 层）
description: FGUI EventContext 本质解析 + CaptureTouch/StopPropagation 原理 + 完整触摸调用链（纯研究，无代码改动）
related_projects:
  - project_richtext_link_tip
  - project_fgui_package
---

# FGUI EventContext 机制 (全赛季通用) - context:CaptureTouch/StopPropagation 是什么、在哪定义

## 本次任务

解释 `context:CaptureTouch()` / `context:StopPropagation()` 这两个 context 方法：是什么、在哪定义、什么作用、涉及哪些底层知识。**纯讲解，无代码改动。**

## 核心结论（最重要）

`context` 是 FGUI **C# 原生 `EventContext` 对象**，`CaptureTouch`/`StopPropagation` 是它的 C# 方法，通过 xLua 桥接调到 Lua。**Lua 里没有任何定义**（grep `function.*[:.]CaptureTouch|function.*[:.]StopPropagation|EventContext` 在整个 `Assets/StreamingAssets/script` 目录无命中）。

## context 从哪来：完整调用链

```
玩家手指按下 → Unity 输入
FGUI C# InputProcessor 按命中规则找第一个 touchable 且含点击点的 GObject
  → new EventContext（装 position / sender / inputEvent）
  → 派发 GObject.onTouchBegin（EventListener）
  → xLua/SLua 桥接调到 Lua 回调
  → function(context) 拿到这个 EventContext
```

Lua 侧注册入口在 `base/module/node/fguiNode/base.lua`，全是把 Lua 函数挂到原生节点的事件上：

```lua
function clsNode:setTouchBeginFunc(func)
    self._rootUd.onTouchBegin:Set(func)   -- _rootUd = 原生 C# GObject userdata
end
```

## 方法定义位置

| 角色 | 在哪 | 说明 |
|------|------|------|
| Lua 注册入口 `setTouchBeginFunc/Move/End` | `base/module/node/fguiNode/base.lua:89-99` | `self._rootUd.onTouchXxx:Set(func)` |
| `setTouchUpFunc` | `base.lua:106-117` | 实际是 `onClick:Set`（名字陷阱，不是 onTouchEnd） |
| `CaptureTouch` / `StopPropagation` | **不在 Lua**，在 FairyGUI C# `EventContext.cs` | 第三方库 FairyGUI-unity，xLua 桥接 |

`self._rootUd` = FGUI 原生 C# GObject（userdata），所有事件都挂在它身上。读数据也是直接读原生字段，如 [TroopEdit.lua:1329](../../../../Assets/StreamingAssets/script/s8/panel/troop/TroopEdit.lua#L1329)：

```lua
function clsPanel:getTouchPos(context)
    local pos = context.inputEvent.position   -- 读原生字段：触摸坐标
    return self:globalToLocal(pos)
end
```

## EventContext 常用成员（Lua 可直接读/调）

| 成员 | 类型 | 用途 |
|------|------|------|
| `context.inputEvent.position` | 字段 | 触摸屏幕坐标（读它再 globalToLocal） |
| `context.sender` | 字段 | 触发事件的节点 |
| `context.data` | 字段 | 事件附带数据 |
| `context:StopPropagation()` | 方法 | 停止冒泡 |
| `context:CaptureTouch()` | 方法 | 锁定触摸序列给当前节点 |
| `context:preventDefault()` | 方法 | 取消默认行为（标准 FGUI API） |

## CaptureTouch vs StopPropagation（本质区别）

| | StopPropagation | CaptureTouch |
|---|---|---|
| 管 | 事件**冒泡方向**（往上冒不冒） | 触摸事件**归属**（后续跟谁） |
| 解决 | 子节点处理后别打扰父节点 | 拖拽时把 move/end 锁回拖拽源 |
| 影响 | 只当前这一个事件 | 本次触摸后续所有 move/end |
| 调用时机 | 任意事件 | **必须 onTouchBegin**（按下时才有意义） |
| 一句话 | "别往上广播了" | "这根手指接下来的事都归我管" |

## 三个底层概念

1. **冒泡（bubbling）**：FGUI 节点是 DOM 式树形结构，事件从被点子节点逐层往父节点上报直到根。`StopPropagation()` 在当前层掐断。
2. **三阶段事件**：一次点击 = `onTouchBegin → onTouchEnd → onClick` 一串，三者**独立、各自冒泡**。StopPropagation 只挡当前那个事件，要全拦得每阶段各调一次。
3. **触摸捕获**：拖拽基础。正常 move/end 发给"手指当前位置的节点"，拖拽时手指会滑出源节点导致事件丢失；`CaptureTouch()` 在按下时锁定后续事件归属源节点。

## 典型场景：TroopEdit 编队卡（s8，跨赛季结构一致）

```lua
-- comCard 支持长按拖拽换位：按下时锁定触摸序列
comCard:setTouchBeginFunc(function(context)
    context:CaptureTouch()                  -- 锁定，后续 move/end 稳定回到这张卡
    self:onComHeroCardTouchBegin(fpos, context)
end)
comCard:setTouchMoveFunc(function(context)  -- 拖动换位（事件稳定回到这张卡）
    self:onComHeroCardTouchMove(fpos, context)
end)

-- btnCancel 是 comCard 子节点：点取消要阻止冒泡到 comCard，否则同时触发卡片点击逻辑
btnCancel:setTouchUpFunc(function(context)  -- setTouchUpFunc = onClick（不是 touchEnd）
    context:StopPropagation()
    ... troopObj:removeForce(fpos)
end)
```

## 关联

- 通用原理与速查见 [project_fgui_event_context](../projects/project_fgui_event_context.md)
- 富文本 onClickLink vs onClick、comCard/rangeTouch 命中拦截（应用层）见 [project_richtext_link_tip](../projects/project_richtext_link_tip.md)
