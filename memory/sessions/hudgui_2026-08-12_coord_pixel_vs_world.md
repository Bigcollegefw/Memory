---
project: hudgui
date: 2026-08-12
seasons: s1~s9, s1001 通用
description: HUD 像素坐标数值语义 + Unity 坐标空间全景 + 像素≠米的认知纠正（纯答疑，无代码改动）
related_projects:
  - project_hudgui
---

# HUD 坐标数值语义与 Unity 坐标空间 (s1~s9, s1001 通用) - 像素 vs 世界坐标

## 本次任务
用户问：entityInfoIcon.lua 的 `updateBottomIcons` 设的坐标数值和 Unity 层坐标的对应关系；Unity 里局部坐标/屏幕坐标的关系；Unity 默认单位是不是 1m、项目里 Lua 对应 Unity 世界坐标是多少。纯答疑，无代码改动。

## 改动文件
无。

## 核心结论（可复用心智模型）
1. `updateBottomIcons` 里所有数值（图标宽 26 / 间距 5 / 锚点抬高 20 / posY=-95 / posY=115）**全是像素**，属于 HudGui 自有"以锚点为中心、y 向上的像素坐标系"。不是 Unity 的米、不是世界坐标、不是局部坐标。
2. 数据流：`icon.x/y`(Lua) → `HImage.x/y`(C# 字段) → `applyBatch` 拼 `rect=(parent.x+x, parent.y+y, w,h)*lossyScale`(仍像素) → `batchedRects` 数组 → shader。**全程不碰 Unity Transform**——widget 不是 GameObject、没有 Transform，只是一组喂给 `DrawMeshInstanced` 的数据。
3. 唯一用 Unity Transform 的是 `HTemplate.transform.position`（世界坐标锚点），由 `getTransform()` 传入，**Lua 从不写它的数值**（由场景/引擎层设）。
4. **不存在"HUD 像素对应几米"的固定换算**。像素↔世界单位的桥梁是 `StageCamera.unitsPerPixel` + shader `fScale`，fScale 随相机距离变(0.02 近→0.65 远)，非常数。Lua 写的 HUD 数值永远是像素，和米制世界坐标是两套体系，不要直接换算。

## Unity 坐标空间链（通用知识）
```
Local ─(父层级矩阵)→ World ─(worldToCameraMatrix)→ View ─(projectionMatrix)→ Clip·NDC ─(视口映射)→ Screen
 相对父              1单位≈1米                     相机视角                 -1~1                   像素(左下0,0)
```
HUD 是**"世界坐标锚点 + 像素绘制"混合体**：位置用 World(HTemplate.transform)，尺寸/排列用像素(HWidget.x/y/w/h)，fScale 把像素折算成视图空间尺寸再投影。

## updateBottomIcons 数值语义表（代码现状，取自 s9）
| 位置 | 数值 | 语义 |
|------|------|------|
| entityInfoIcon.lua:433 | `_temp:setXY(0, 20)` | HTemplate 锚点抬高 20 像素 |
| :914 | `BOTTOM_ICON_WIDTH = 26` | 图标 26 像素 |
| :924 | `gap = 5` | 间距 5 像素 |
| :927 | `startX = -totalWidth/2 + halfW` | 水平居中对齐(像素) |
| :928 | `posY = 0` (clsTroopInfoHud) | 排在锚点处 |
| :1853 | `posY = -95` (clsFightIconHud) | 锚点下方 95 像素 |
| :1064 | `posY = 115` | 锚点上方 115 像素 |

y 正方向**向上**（和屏幕坐标 y 向下相反），所以 `posY=20` 是抬高、`posY=-95` 是往下。

## 关联文件
| 角色 | 路径 |
|------|------|
| 通用经验(L2) | .claude/memory/projects/project_hudgui.md（坐标变换原理 / 坐标空间全景章节） |
| 代码示例 | Assets/StreamingAssets/script/{sN}/module/sceneUI/entityInfoIcon.lua |
| shader | Assets/csharp/external/HudGui/Resources/Hud-Image.shader |