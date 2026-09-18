---
name: project_ui_panel_pattern
description: UI面板架构模式 — 不分离 vs 分离、DataMgr/Helper 使用决策、项目统计 (s1~s9 通用)
type: project
---

# UI 面板架构模式 (s1~s9 通用)

## 项目统计

| 维度 | 数量 | 占比 |
|------|------|------|
| Panel 文件总数 | ~911 | 100% |
| 不分离模式（逻辑在 Panel 内） | ~905 | ~99.3% |
| PANEL_LOGIC_BASE 分离模式 | 6 | <0.7% |
| 有专属 DataMgr（panel 级） | ~19 | ~4% |
| 有专属 Helper | ~10 | ~2% |
| DataMgr + Helper 同时存在 | 3 | <1% |

## 三种设计层级

### L1 — 极简型（>90%）

单个 .lua 文件，逻辑全在 Panel 类内部。使用 module 级共享 DataMgr。

```lua
clsPanel = PANEL_WINDOW.clsPanel:Inherit()

function clsPanel:InitFunc(params)
    self._accDataMgr = ACC_DATA_MGR.getInst()  -- module 级共享
    self:registerNetEvent("c_xxx", function(...) self:updateUI(...) end)
    self:initPanel()
end

function clsPanel:getBtnConf()
    return { ["btnConfirm"] = { onTouchUp = function() self:close() end } }
end
```

### L2 — 中等型（~5%）

专属 Helper **或** 专属 DataMgr 二选一。

### L3 — 重量型（<1%）

专属 DataMgr + 专属 Helper + 子面板。仅 rageSkill / job / underpass。

## 设计决策树

```
新建 UI 模块
├─ 要不要专属 DataMgr?
│   ├─ 数据被 2+ Panel 共享 → module/ 级共享 DataMgr
│   ├─ 仅本模块用，但协议 > 3 个 且 缓存表 > 3 个 → panel 级 DataMgr
│   └─ 1-2 个协议，简单缓存 → Panel 内 registerNetEvent
│
├─ 要不要专属 Helper?
│   ├─ 纯计算/格式化 > 10 个函数 且 > 200 行 → 建 Helper
│   ├─ 特效/音效/场景逻辑混在 UI → 建 Helper 抽离
│   └─ 几个简单转换 → local function
│
├─ 要不要子面板?
│   ├─ 弹窗对比/确认/选择 → 建子面板
│   └─ tab 切换 → _curPage 分支
│
└─ 要不要 PANEL_LOGIC_BASE 分离?
    └─ 同 UI 壳 + 根本不同的业务模式（pType 参数切换）→ 分离
       其他 99% 场景 → 不分离
```

## 核心原则

> **先从 L1 极简型开始写，随着代码膨胀自然演进。不要一开始就建 DataMgr + Helper。**

## 两种分离模式对比

| 维度 | _curPage 模式 (RageSkill) | PANEL_LOGIC_BASE 分离 |
|------|--------------------------|----------------------|
| 切换方式 | `_curPage` if-else | `switchLogicObj(pType)` |
| 适用场景 | 同数据不同视图 | 同 UI 壳不同业务模式 |
| 项目占比 | <1% (3个) | <1% (6个) |
| 按钮绑定 | Panel.getBtnConf() | Logic.getBtnConf() → base 自动注册 |

## 相关会话

- [ui_panel_pattern_2026-06-26_rageskill_design_analysis.md](../sessions/ui_panel_pattern_2026-06-26_rageskill_design_analysis.md) — RageSkill 分析 + 全量统计 + 开发选择指南
- [session_hero_2026-06-23_panel_logic_pattern.md](../sessions/session_hero_2026-06-23_panel_logic_pattern.md) — Panel/Logic 分离模式全景分析
