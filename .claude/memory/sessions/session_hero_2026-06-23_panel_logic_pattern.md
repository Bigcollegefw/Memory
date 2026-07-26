---
project: hero
date: 2026-06-23
seasons: s1~s9 + s1001 通用
description: 梳理 PANEL_FULL_SCREEN + PANEL_LOGIC_BASE 分离模式的项目使用情况，总结 UI 模块设计原则
related_projects:
  - project_hero
---

# UI 架构模式 — Panel / Logic 分离 vs 不分离

## 调查结果

全项目 ~911 个 Panel 文件中，**仅 6 个**使用了 Panel + Logic 分离模式（**< 0.7%**）：

| # | Panel | 基类 | Logic 类 | Logic 变体 |
|---|-------|------|---------|-----------|
| 1 | **HeroCamp** | PANEL_FULL_SCREEN | HERO_LOGIC_BASE | my / reward / preview |
| 2 | **HeroSkill** | PANEL_SUB_COM | HERO_LOGIC_BASE | detail / upgrade / reward / lock |
| 3 | **HeroSkillDetail** | PANEL_FULL_SCREEN | HERO_LOGIC_BASE | detail / upgrade / reward / lock |
| 4 | **ChoosePlace** | PANEL_FULL_SCREEN | PANEL_LOGIC_BASE | birth |
| 5 | **ResBuildInfo** | PANEL_WINDOW | PANEL_LOGIC_BASE | farm / wood / metal / learn / shop |
| 6 | **UserInfo** | PANEL_FULL_SCREEN | PANEL_LOGIC_BASE | my / otherChat |

其余 ~905 个 Panel（~99.3%）把所有逻辑直接写在 Panel 类自身。

## 什么时候用分离模式

**唯一标准：同一个 UI 容器需要展示多种根本不同的数据/交互。**

| Panel | 为什么分离 |
|:--|:--|
| HeroCamp | 同一个 3D 英雄展示界面，MY 要有升级/加点/技能，PREVIEW 只展示不能操作，REWARD 是奖励领取 |
| HeroSkillDetail | 技能详情/升级材料/奖励预览，三种完全不同的底部面板内容 |
| ResBuildInfo | 农场/伐木场/矿场/学院/商店 — 5 种资源建筑，每种有不同属性面板 |
| ChoosePlace | 出生地选择 / 转生选择，流程不同 |
| UserInfo | 自己的信息（可编辑） / 别人的信息（只读），操作按钮完全不同 |

**共同特征**：有一个 `pType` 参数，根据类型切换 logic 对象，同一套 UI 框架呈现完全不同内容。

## 什么时候不用分离模式

**99% 的 UI 面板都属于这一类**。逻辑直接写在 Panel 类文件里：

```lua
-- 典型的不分离写法
clsPanel = PANEL_WINDOW.clsPanel:Inherit()

function clsPanel:InitFunc(titleId, desId)  -- 逻辑在 Panel 自身
    self._data = loadData()
    self:updateUI(self._data)
end

function clsPanel:getBtnConf()  -- 按钮绑定也在 Panel
    return { ["btnConfirm"] = { onTouchUp = function() self:close() end } }
end
```

**适用条件**：
- 面板只展示一种数据/交互模式
- 没有"同 UI 不同模式"的切换需求
- 不需要运行时替换业务逻辑对象

## 设计决策树

```
要新建一个 UI 面板
  │
  ├─ 同一个面板壳子要支持多种完全不同的业务模式?
  │    │ (pType 参数切换不同 Logic)
  │    └─ YES → 用分离模式
  │         Panel  = PANEL_FULL_SCREEN:Inherit()
  │           负责: 通用 UI 框架、相机、动画、按钮壳
  │         Logic  = PANEL_LOGIC_BASE:Inherit()
  │           负责: 数据管理、事件、网络、业务按钮
  │         创建: clsPanel:switchLogicObj(pType, ...)
  │
  └─ NO → 简单写就行
       Panel = PANEL_WINDOW/FULL_SCREEN/POPUP/SUB_COM:Inherit()
       所有逻辑在 InitFunc/updatePanel/getBtnConf 里
       不要建 logic/ 子目录、不要 createLogicObj
```

## 两种模式的职责对照

| 职责 | 分离模式 | 不分离模式 |
|:--|:--|:--|
| UI 渲染、控制器切换 | Panel (HeroCamp.lua) | Panel 自身 |
| 按钮绑定 | Logic.getBtnConf() → logicBase 自动注册 | Panel.getBtnConf() → base.lua 自动注册 |
| 数据管理 | Logic._heroInfo 等 | Panel._data 等 |
| 事件/网络监听 | Logic.registerHookEvent | Panel.registerHookEvent |
| 定时器 | Logic.createOnceTimer | Panel / self |
| 切换业务模式 | switchLogicObj(pType) | 不需要 |

## 项目中的继承层级

```
clsObject (class.lua) — 根类
├─ UI_TEMPLATE → Panel 基类链
│   └─ PANEL.clsPanel (base.lua)
│       ├─ PANEL_FULL_SCREEN (338 files)   ← HeroCamp 等的基类
│       ├─ PANEL_WINDOW     (408 files)
│       ├─ PANEL_POPUP      ( 57 files)
│       └─ PANEL_SUB_COM    (108 files)   ← HeroSkill 的基类
│
└─ PANEL_LOGIC_BASE.clsObj (logicBase.lua) — 纯逻辑对象
    └─ HERO_LOGIC_BASE.clsObj (hero/logic/base.lua)
        ├─ HeroCampMY     (my.lua)
        ├─ HeroCampREWARD (reward.lua)
        ├─ HeroCampPREVIEW(preview.lua)
        └─ HeroSkillDetail*(detail/upgrade/reward/lock)
```

## 注意事项

- **不要跟风用分离模式**：项目里 99.3% 的 Panel 都不分离，说明这不是默认做法
- **新建简单面板**：直接从 PANEL_WINDOW 或 PANEL_FULL_SCREEN 继承，逻辑全写在一个文件
- **只有同 UI 多模式时才考虑分离**：如果未来需要加预览模式、只读模式等，可以考虑加 Logic 层，但初期没必要
- **分离模式下 Panel 和 Logic 相互持有引用**：Panel._logicObj ↔ Logic._panel，形成了双向引用。释放时 Panel 调 `logicObj:release()` 断开

## 关联文件

| 角色 | 路径 |
|:--|:--|
| Panel 基类 | `base/module/fairyGUI/panel/base.lua` |
| 全屏 Panel | `base/module/fairyGUI/panel/fullScreenPanel.lua` |
| Popup Panel | `base/module/fairyGUI/panel/popupPanel.lua` |
| Window Panel | `base/module/fairyGUI/panel/windowPanel.lua` |
| 子组件 Panel | `base/module/fairyGUI/panel/subComPanel.lua` |
| Logic 基类 | `base/module/fairyGUI/panel/logicBase.lua` |
| 英雄 Logic 基类 | `s7/panel/hero/logic/base.lua` |
| 分离模式示例 | `s7/panel/hero/HeroCamp.lua` |
| 不分离示例 | `s7/panel/rules/Rules.lua` |
