---
project: herosample
date: 2026-07-06
seasons: s1~s1001 通用
description: HeroSample ComSkillTips 弹窗 Y 轴随窗口比例漂移——对比 WarMail 定位算法的调试过程与根因
related_projects:
  - project_hero_sample
  - project_ui_panel_pattern
related_sessions:
  - herosample_2026-07-02_skill_detail_popup
---

# HeroSample (s1~s1001 通用) - ComSkillTips Y 轴漂移调试

## 问题

HeroSample 面板中点击技能图标弹出 ComSkillTips，窗口比例偏向正方形时弹窗在 Y 轴方向随窗口变换上下偏移。WarMail 中同样的弹窗无此问题。

## 对比分析

### 锚点计算公式差异

| | WarMail `setSkillIcon` | HeroSample `showSkillTips`（原版） | HeroSample（修复后） |
|---|---|---|---|
| 文件 | `s1/module/warMailLibrary.lua:3527-3528` | `s1/panel/heroSample/HeroSample.lua:296-297` | 同 |
| X 锚点 | `skillIcon:getX() + offx` (−10) | `offx` (0) | `offx` (0) |
| Y 锚点 | `skillIcon:getY() + h/2` | **`skillIcon:getHeight() / 2`** | **`offx` (0)** |
| 依赖 | getX, getY, height | **仅 height** | **无** |
| 计算时机 | 渲染时捕获（闭包） | **touch 时实时读取** | **touch 时，但不读 height** |

### 根因

**`comSkill:getHeight()` 在窗口比例变化后返回值不稳定。** 锚点 `y = h/2` 依赖这个不稳定的高度值，导致弹窗 Y 位置漂移。

修复 `y = 0`（top-left 锚点）去掉了对 `getHeight()` 的依赖，锚点固定在 comSkill 本地坐标系原点，不再随高度变化。

WarMail 不受影响的原因：`h = skillIcon:getHeight()` 在列表渲染阶段闭包捕获，之后窗口变化不会重新读取。而 HeroSample 每次 touch 触发时实时读取 `getHeight()`，读到的是窗口变化后的值。

### 被排除的猜测

1. ❌ **n105 的 FGUI Relations** — 用户确认 n105 没有 Relations 约束
2. ❌ **`setControllerIndex` 覆盖 `setXY`** — 控制器页如果不控制 position 属性，顺序不影响；且修复仅改了锚点公式，没动控制器

## FGUI 坐标系统（C# 源码验证）

### localToGlobal 链路

```
Lua: clsNode:localToGlobal(pt)
  → base.lua:481 → self._rootUd:LocalToGlobal(pt)
    → GObject.cs:1569 → displayObject.LocalToGlobal(pt)
      → DisplayObject.cs:1477 → cachedTransform.TransformPoint(pt.x, -pt.y, 0)
        → WorldToScreenPoint → screen coords
```

**结论**: `localToGlobal(Vector2(lx, ly))` 输入的是**对象本地坐标系**的坐标，(0,0)=对象左上角。所有父级变换（位移、缩放）由 `TransformPoint` 自动处理。

### 与 UGUI 对照

| 概念 | UGUI | FGUI |
|------|------|------|
| 本地→屏幕 | `TransformPoint` + `WorldToScreenPoint` | `localToGlobal(Vector2)` |
| 屏幕→本地 | `ScreenPointToLocalPointInRectangle` | `globalToLocal(Vector2)` |
| 设计尺寸 | `rect.height`（已含缩放） | `getHeight()`（不含缩放） |
| 实际像素 | 同 rect.height | `getHeight() * getScaleY()` |
| 布局刷新 | `LayoutRebuilder.ForceRebuild` | `ensureBoundsCorrect()` |

## 关键源码位置

| 文件 | 行号 | 内容 |
|------|------|------|
| `FairyGUI/Scripts/UI/GObject.cs` | 1569 | `LocalToGlobal(Vector2 pt)` |
| `FairyGUI/Scripts/Core/DisplayObject.cs` | 1477 | `DisplayObject.LocalToGlobal` |
| `slua/LuaObject/Custom/Lua_FairyGUI_GObject.cs` | 817 | Lua 绑定 |
| `base/module/node/fguiNode/base.lua` | 481 | `clsNode:localToGlobal` 封装 |
| `s1/module/warMailLibrary.lua` | 3525-3528 | WarMail 锚点计算（正常参考） |
| `s1/panel/heroSample/HeroSample.lua` | 295-297 | HeroSample 锚点计算（已修复） |

## 可复用模式

### ComSkillTips 定位算法模板

```lua
-- 锚点用固定值（不依赖 getHeight/Width），避免布局变化导致漂移
local offx = 0
local x = offx
local y = offx  -- top-left 锚点，稳定
-- 或使用 getX()/getY() 跟踪图标在父容器中的位置变化
-- local x = skillIcon:getX() + offx
-- local y = skillIcon:getY()  -- 注意：不要加 h/2，除非高度完全稳定

local lpos = skillIcon:localToGlobal(Vector2(x, y))
local pos = panel:globalToLocal(Vector2(lpos[1], lpos[2]))
-- ... boundary check ...
skillDetail:setXY(lastX, lastY)
```

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `s1/panel/heroSample/HeroSample.lua` |
| 对比参考 | `s1/module/warMailLibrary.lua` → `setSkillIcon()` (L3482-3566) |
| FGUI 层级 | `.claude/fgui_hierarchy/HeroSample.md` → `supz1n` / `oaqu1q` (n105) |
| C# 坐标源码 | `Assets/FairyGUI/Scripts/UI/GObject.cs:1569` |
