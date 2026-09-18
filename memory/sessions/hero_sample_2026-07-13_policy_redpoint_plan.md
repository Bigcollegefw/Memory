---
project: hero_sample
date: 2026-07-13
seasons: 仅 s1
description: 为政厅面板拜师列表项和主界面 btnPolicy 添加红点，逻辑复用 btnBaiShi 的 HERO_SAMPLE_DATA_MGR 模式（方案已制定，待确认后实现）
related_projects:
  - project_hero_sample
  - project_ui_panel_pattern
---

# 拜师系统 (仅 s1) - 政厅/btnPolicy 红点方案

## 本次任务
分析 `DailyBusiness.lua` 的 FGUI 绑定关系（`getWidgetChild("listWork")` 调用链），并制定在政厅拜师列表项和主界面 btnPolicy 两处添加拜师红点的方案。

## 当前状态
**方案已制定，待用户确认 3 个问题后实施。** 尚未改任何代码。

## FGUI 绑定分析

### 问题：`DailyBusiness.lua` 的 `self:getWidgetChild("listWork")` 为什么能拿到？

`DailyBusiness.lua` 的 `clsDailyPanel` 不是在 `MainTask` 面板中使用，而是在 **Policy (内政) 面板** 中：

[Policy.lua:31-35](Assets/StreamingAssets/script/s1/panel/policy/Policy.lua#L31-L35):
```lua
local conf = {
    ["DAILY_BUSINESS"] = {
        cls = DAILY_BUSINESS.clsDailyPanel,
        widgetPath = {"DailyWork"},  -- ★ 关键：指定了 widgetPath
    },
}
self:createSubPanel(conf)
```

调用链：
```
Policy 面板 (@Policy/Policy owdjs)
  └─ createSubPanel: widgetPath = {"DailyWork"}
       └─ SUB_PANEL.create(): com = mainPanel:getWidgetChild("DailyWork")
            └─ clsDailyPanel._com = Policy 包 DailyWork 组件 (t0rc12)
                 └─ self:getWidgetChild("listWork")
                      → DailyWork:GetChild("listWork")  ✅ Policy/DailyWork 的直接子节点
```

**对比**: `MainTask.lua` 引用 `DAILY_TASK.clsDailyPanel`（DailyTask.lua），**无 `widgetPath`**，`_com` = 根组件 `Task/MainlineTask`，用的是 `listDaily`。

### FGUI 层级定位

**Policy 包** (`4slkrgpy`):
```
Policy (owdjs)                     ← Policy 面板根组件
  ├─ Image imgBg
  ├─ Component QueueBuild
  ├─ Component QueueTech
  └─ Component DailyWork (t0rc12)  ← widgetPath 定位到这里
       ├─ Image n37
       ├─ Group n31
       ├─ List listWork            ← 就是这个！item: ComWork (t0rc14)
       ├─ Image n38
       └─ Group n40
```

**`listWork` 的列表项模板 — Policy/ComWork (`t0rc14`)**:
```
ctrl: lock/limit/Done/video/effTime
- extGLoader ImgDis
- extGLoader ImgTitle
- Button n6
- Component btnReward
- Component btnClassicsTime
- TextField title
- Group groupNum
- Component RedPoint     ← 红点节点（大写 R，区别于 comRedPoint）
- Image n34
```

**Main 包** (`kl0q9k46`):
```
Main (根组件)
  ├─ ...各种按钮...
  └─ Button btnPolicy         ← 政厅入口按钮
       └─ Component RedPoint  ← 红点节点（已存在，MainUI.updatePolicyRp 在用）
```

## 实现方案（待确认）

### 改动 1: `s1/panel/task/DailyBusiness.lua` — 政厅拜师列表项红点

**① `InitFunc` 中注册钩子**（约 L27 `registerHookEvent` 末尾新增）：
```lua
self:registerHookEvent(HOOK.HookType.OnHeroSampleRedPointChange, function(self)
    if clsObject.isValid(self._heroSampleItem) then
        UI_FUNCLIB.updateRedPoint(self._heroSampleItem:getWidgetChild("RedPoint"),
            HERO_SAMPLE_DATA_MGR.getInst():checkHasRp())
    end
end)
```

**② `addHeroSampleItem` 中，`bUnlock` 块内新增初始红点**：
```lua
if bUnlock then
    itemSub:getWidgetChild("n6"):setTouchUpFunc(function()
        PANEL.create(nil, "HERO_SAMPLE")
    end)
    itemSub:setTouchUpFunc(function() end)
    -- ★ 新增：初始红点
    UI_FUNCLIB.updateRedPoint(itemSub:getWidgetChild("RedPoint"),
        HERO_SAMPLE_DATA_MGR.getInst():checkHasRp())
end
```

并发控制：`bUnlock` false 时不调 `getInst()`，mgr 不创建（与 btnBaiShi 的 `updateHeroSampleBtn` 模式一致）。

### 改动 2: `s1/panel/main/MainUI.lua` — btnPolicy 按钮红点

**① `updatePolicyRp` (L363-368) 新增 HeroSample 判断**：
```lua
function clsPanel:updatePolicyRp()
    local bUpdate, hasPveRp, hasCoinRp = AUTO_CHESS_LIB.getPolicyRp()
    local hasAutoChessRp = hasPveRp or hasCoinRp
    local bUnlockHeroSample = TASK_DATA_MGR.getInst():getChapterId() > DATA_HERO_SAMPLE.getConstValue(3)
    local hasHeroSampleRp = bUnlockHeroSample and HERO_SAMPLE_DATA_MGR.getInst():checkHasRp()
    local hasRp = self._hasDailyTips or (bUpdate and hasAutoChessRp) or hasHeroSampleRp
    UI_FUNCLIB.updateRedPoint(self:getWidgetChild("btnPolicy", "RedPoint"), hasRp)
end
```

**② `regEvents` 中注册钩子**（约 L738 `c_daily_business_info` 附近）：
```lua
self:registerHookEvent(HOOK.HookType.OnHeroSampleRedPointChange, function(self)
    self:updatePolicyRp()
end)
```

### 红点数据流（新增两条路径）

```
服务端 c_sync_hsample_redpoint(tag)
  → HERO_SAMPLE_DATA_MGR._redPoint = tag
    → HOOK.doHook(OnHeroSampleRedPointChange)
      ├─ MainRightUp:updateHeroSampleRP  → btnBaiShi.ComRedPoint  （已有）
      ├─ MainUI:updatePolicyRp           → btnPolicy.RedPoint      ← ② 新增
      └─ DailyBusiness 钩子              → ComWork.RedPoint        ← ① 新增
```

## 关键决策

### 复用 btnBaiShi 的 DataMgr 模式
- **选**: 方案B（服务端推送 `c_sync_hsample_redpoint`），和 btnBaiShi 完全一致
- **原因**: 不需要客户端自己算（避免 `curSampleHeroType=-1` 等坑），服务端推 tag 最准确
- **数据源**: `HERO_SAMPLE_DATA_MGR.getInst():checkHasRp()`
- **消红点**: 拜师完成/领奖后服务端自动重推 `false`；首次拜师后面板已补发 `s_req_hsample_redpoint()`

### 防止懒加载 mgr 被过早创建
- btnPolicy 红点: 用 `bUnlockHeroSample` 做短路判断，未解锁不调 `getInst()`
- 政厅红点: `addHeroSampleItem` 只在 `bUnlock` 为 true 时调用 `getInst()`

## 可复用模式

### Policy/DailyWork → listWork 的 FGUI 绑定
- Policy 面板通过 `widgetPath = {"DailyWork"}` 将 `clsDailyPanel` 绑到 `Policy/DailyWork` 组件
- `listWork` 的 item 模板是 `Policy/ComWork`（非 Task 包的 `ComWork`）
- `MainTask.lua` 用的是 `DAILY_TASK.clsDailyPanel`（DailyTask.lua），无 widgetPath，直接绑到 `Task/MainlineTask` 根组件，用的是 `listDaily`
- **两个 `clsDailyPanel` 是不同文件的不同类**，只是恰好同名

### 红点组件命名差异
| 位置 | 红点节点名 |
|------|-----------|
| Main>btnBaiShi | `ComRedPoint` (大写C) |
| Main>btnPolicy | `RedPoint` |
| Main 其他按钮 | `comRedPoint` (小写c) |
| Policy>ComWork | `RedPoint` |

## 关联文件

| 角色 | 路径 |
|------|------|
| **待改** | `s1/panel/task/DailyBusiness.lua` — addHeroSampleItem + InitFunc 钩子 |
| **待改** | `s1/panel/main/MainUI.lua` — updatePolicyRp + regEvents 钩子 |
| 复用 DataMgr | `s1/module/heroSampleDataMgr.lua` — HERO_SAMPLE_DATA_MGR（方案B） |
| 参考实现 | `s1/panel/main/MainRightUp.lua` — updateHeroSampleBtn/RP（btnBaiShi 红点） |
| 子面板载体 | `s1/panel/policy/Policy.lua` — createSubPanel 含 widgetPath={"DailyWork"} |
| FGUI 根组件 | Policy 包 `DailyWork` (`t0rc12`) — 含 `List listWork` |
| FGUI 列表项 | Policy 包 `ComWork` (`t0rc14`) — 含 `Component RedPoint` |
| FGUI 入口按钮 | Main 包 `btnPolicy` — 含 `RedPoint` |
| 钩子枚举 | `base/module/hook/normalHook.lua` — `OnHeroSampleRedPointChange` |
| 红点接口 | `s1/module/uifunclib.lua` — `updateRedPoint` |
| 历史记忆 | `.claude/memory/sessions/hero_sample_2026-07-12_baishi_redpoint.md` — btnBaiShi 红点完整实现 |
