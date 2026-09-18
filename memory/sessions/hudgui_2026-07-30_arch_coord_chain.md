---
project: hudgui
date: 2026-07-30
seasons: s1~s9, s1001 通用
description: 纯研究任务——梳理 HudGui 框架架构/坐标原理/Unity+Lua 连接链路，无代码改动
related_projects:
  - project_hudgui
---

# HUD 框架梳理 (s1~s9, s1001 通用) - 架构与坐标链路梳理

## 本次任务
用户要理解 HudGui（头顶血条/名字/图标渲染框架）的：类图、设计知识、怎么用、怎么连到 Unity 和 Lua、坐标对应 Unity 什么坐标、为什么这样设计。纯阅读梳理，**未改任何代码**。

## 改动文件
无代码改动。本次是建立模块认知。

## 产出
完整架构梳理已固化到 project_hudgui.md（L2），含：类图、坐标变换原理（含shader公式）、Unity/Lua 连接链路、端到端调用链、踩坑点。本 session 只记录"本次怎么查的"。

## 关键入口（本次怎么定位的，供复用）
- C# 框架源码：Assets/csharp/external/HudGui/*.cs（8类）+ Resources/Hud-*.shader（3个）
- **Unity 每帧驱动入口**：全局搜 namespace HudGui 的引用，定位到 gameRootScript.cs:236（唯一C#调用点，Update里 updateLogic）
- **shader 查坐标**：Shader.Find("HudGui/Image") → Assets/csharp/external/HudGui/Resources/Hud-Image.shader，vert 函数是坐标变换核心
- **Lua 桥接**：SLua（非xlua）。注册在 Assets/slua/Editor/CustomExport.cs:119-126，胶水在 Assets/slua/LuaObject/Custom/Lua_HudGui_*.cs
- **Lua 业务入口**：sceneUI/hudBase.lua（HTemplate封装，clsHudBase 父类 clsUIBase）+ base/module/uifunclib.lua（createHudImage/createHudProgressBar 工厂）
- **Lua 调用点示例**：resIcon.lua:57(HText)、entityInfoIcon.lua、npcIcon.lua、outsideBuildIcon.lua、cameraHandler.lua(相机)

## 关键结论
- HudGui 自研框架，核心动机：GPU Instancing 把成百上千个3D头顶UI用几个drawcall画完；动态图集保证共用纹理；Burst Job多线程剔除；绕开FGUI逐对象开销。
- 坐标：HTemplate.transform=Unity世界坐标；HWidget.x/y/w/h=像素局部偏移；shader里fScale做距离自适应缩放后投影。
- HRenderer 懒加载：第一个 HTemplate 构造时才诞生，无显式Instantiate。

## 关联文件
| 角色 | 路径 |
|------|------|
| 通用经验(L2) | .claude/memory/projects/project_hudgui.md |
| C#框架 | Assets/csharp/external/HudGui/ |
| Unity驱动 | Assets/csharp/engine/gameRootScript.cs |
| SLua桥接 | Assets/slua/Editor/CustomExport.cs, Assets/slua/LuaObject/Custom/Lua_HudGui_*.cs |
| Lua封装 | {sN}/module/sceneUI/hudBase.lua |

## 后续工作
- [ ] 确认 hudBase.lua:12 的 bDynamic 参数是否为废弃功能（C#构造函数不接，疑似动态排序挪到 getDynamicTemplateSort）
