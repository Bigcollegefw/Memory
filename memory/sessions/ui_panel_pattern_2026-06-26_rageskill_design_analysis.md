---
project: ui_panel_pattern
date: 2026-06-26
seasons: s1~s9 通用
description: RageSkill 战意技模块设计模式分析 + 项目 Panel 设计模式全量统计 + 开发选择指南
related_projects:
  - project_ui_panel_pattern
related_sessions:
  - session_hero_2026-06-23_panel_logic_pattern
---

# UI Panel 设计模式 (s1~s9 通用) — RageSkill 分析 + 全量统计

## 本次任务

分析 RageSkill 战意技模块的页面逻辑设计，统计项目中 DataMgr/Helper 的分布，给出新模块开发时的模式选择指南。

## 改动文件

无代码改动，纯分析。

## RageSkill 模块结构

```
s6/panel/rageSkill/
├── Main.lua              (19KB — Panel 本体, _curPage 分支切换)
├── RageSkillDataMgr.lua  (145KB — 网络事件 + 数据缓存, 单例)
├── RageSkillHelper.lua   (32KB — 纯函数: 计算/格式化/特效)
└── RefineSkill.lua       (3KB — 洗练对比子面板)
```

### 架构层级

```
Network → RageSkillDataMgr (事件注册/数据缓存/_nodeTbl/_skillTbl/...)
              ↓ 通过全局函数 PANEL_RAGE_SKILL_MAIN.xxx() 通知
         Main.lua (UI 更新: _curPage == PAGE_SKILL / PAGE_REFINE 分支)
              ↓ 调纯函数
         RageSkillHelper (format/calc/effect)
```

### 设计特点

1. **页面切换**: `_curPage` (PAGE_SKILL=0 / PAGE_REFINE=1) + if-else 分支，不是 Logic 对象切换
2. **数据流**: DataMgr → 全局函数 → Panel 实例方法（发布-订阅变体）
3. **函数组织**: 大量文件级 `local function`（15+ 个），用 `self` 参数传 Panel 实例
4. **按钮绑定**: `getBtnConf()` 返回 tab 按钮配置，根据 `_curPage` 切换行为
5. **左右联动**: 左侧技能列表点击时根据页面决定调 `showSkillInfo` 还是同时调 `showRefineInfo`

## 全量统计（s6/panel）

| 维度 | 数量 | 占比 |
|------|------|------|
| Panel 文件总数 | **500+** | 100% |
| 有专属 DataMgr（panel 级） | **19** | ~4% |
| 有专属 Helper | **10** | ~2% |
| **DataMgr + Helper 同时存在** | **3** | **<1%** |
| PANEL_FULL_SCREEN 子类 | ~250 | ~50% |
| PANEL_WINDOW 子类 | ~250+ | ~50% |

### 仅 3 个模块同时有 DataMgr + Helper

- **rageSkill** — RageSkillDataMgr + RageSkillHelper + RefineSkill 子面板
- **job** — JobDataMgr + JobHelper
- **underpass** — UnderpassDataMgr + UnderpassHelper

### DataMgr 分布

| 位置 | 数量 | 用途 |
|------|------|------|
| `s6/module/` | 26 | **跨面板共享**（如 troopDataMgr, fameDataMgr, chatDataMgr） |
| `s6/panel/` | 19 | 单个或少量面板专属 |

### Helper 分布（s6/panel 仅 10 个）

rageSkill, forceSkill, job, underpass, introduction, building, act1086, act1023, act1027, act1028

## 关键决策

### 三种设计层级（按复杂度从低到高）

**L1 — 极简型（>90%）**：单个 .lua 文件，逻辑全在 Panel 类内部。用 module 级共享 DataMgr（如 `ACC_DATA_MGR`、`BANDIT_DATA_MGR`），网络事件直接 `self:registerNetEvent`。

**L2 — 中等型（~5%）**：专属 Helper 或专属 DataMgr 二选一。forceSkill 有 Helper 无 DataMgr，banditChallenge 有 DataMgr 无 Helper。

**L3 — 重量型（<1%）**：专属 DataMgr + 专属 Helper + 子面板。仅 rageSkill / job / underpass。

### 设计决策树

```
新建 UI 模块
├─ 要不要专属 DataMgr?
│   ├─ 数据被 2+ Panel 共享 → module/ 级共享 DataMgr
│   ├─ 仅本模块用，但协议 > 3 个 且 缓存表 > 3 个 → panel 级 DataMgr
│   └─ 1-2 个协议，简单缓存 → Panel 内 registerNetEvent 即可
│
├─ 要不要专属 Helper?
│   ├─ 纯计算/格式化 > 10 个函数 且 > 200 行 → 建 Helper
│   ├─ 特效/音效/场景逻辑混在 UI → 建 Helper 抽离
│   └─ 几个简单转换 → Panel 文件内 local function
│
└─ 要不要子面板?
    ├─ 弹窗对比/确认/选择 → 建子面板
    └─ tab 切换 → _curPage 分支够了，不建子面板
```

### 核心原则

> **先从 L1 极简型开始写，随着代码膨胀自然演进到 L2/L3。不要一开始就建 DataMgr + Helper。**

## 与 PANEL_LOGIC_BASE 分离模式对比

| 维度 | RageSkill（L3 不分离） | PANEL_LOGIC_BASE 分离 |
|------|------------------------|----------------------|
| 切换方式 | `_curPage` if-else | `switchLogicObj(pType)` |
| 适用场景 | 同数据不同视图 | 同 UI 壳不同业务模式 |
| 项目占比 | <1% (3个) | <1% (6个) |
| 复杂度 | 中高 | 高 |
| 按钮绑定 | Panel.getBtnConf() | Logic.getBtnConf() → base 自动注册 |

两者都是**稀有模式**，选择标准：
- 同一套 UI 框架，**数据相同、交互不同**（如技能页 vs 洗练页）→ RageSkill 的 `_curPage` 模式
- 同一套 UI 框架，**数据/交互/权限完全不同**（如 MY vs PREVIEW vs REWARD）→ PANEL_LOGIC_BASE 分离模式

## 注意事项

- RageSkill 是项目中最"重"的设计之一，**不要当成默认范式**
- 新建简单面板默认从 PANEL_WINDOW 或 PANEL_FULL_SCREEN 继承，一个文件搞定
- `_curPage` 模式适合 2-3 个 tab，超过 4 个 tab 考虑重构
- DataMgr 优先放在 `module/` 级（跨 Panel 共享），只有确实只被一个 Panel 使用的协议才放 `panel/` 下
- 全局函数通知模式（`PANEL_RAGE_SKILL_MAIN.onXxx()`）在项目中常见，DataMgr 不直接持有 Panel 引用，通过全局函数解耦

## 关联文件

| 角色 | 路径 |
|------|------|
| RageSkill Panel | `s6/panel/rageSkill/Main.lua` |
| RageSkill DataMgr | `s6/panel/rageSkill/RageSkillDataMgr.lua` |
| RageSkill Helper | `s6/panel/rageSkill/RageSkillHelper.lua` |
| RageSkill 子面板 | `s6/panel/rageSkill/RefineSkill.lua` |
| 极简型示例 | `s6/panel/accelerate/AccelerateMain.lua` |
| 极简型示例 | `s6/panel/PowerDetail/PowerDetail.lua` |
| L2 示例(仅Helper) | `s6/panel/forceSkill/forceSkillMain.lua` |
| Panel 基类 | `base/module/fairyGUI/panel/base.lua` |
| 全屏 Panel 基类 | `base/module/fairyGUI/panel/fullScreenPanel.lua` |
| Logic 基类 | `base/module/fairyGUI/panel/logicBase.lua` |
| Panel/Logic 分离分析 | `.claude/memory/sessions/session_hero_2026-06-23_panel_logic_pattern.md` |

## 后续工作

- 后续开发新 UI 模块时，参考此决策树选择模式
