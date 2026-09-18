---
project: hero_sample
date: 2026-07-01
seasons: 仅 s1
description: 主界面加 btnHeroSample 按钮入口 + HeroSample 面板模板完善 + MainRightUp 按钮显隐/折叠机制详解
related_projects:
  - project_hero_sample
  - project_hero
  - project_ui_panel_pattern
---

# 拜师系统 (s1) - 主界面按钮入口 + 面板模板

## 本次任务

在 S1 主界面 `ComMainActivity` 添加 `btnHeroSample` 按钮，点击打开 `HERO_SAMPLE` 面板，完善面板基础模板。解锁条件：完成第三章任务 3007 + 建造绘英楼。

## 改动文件

| 操作 | 文件 | 说明 |
|------|------|------|
| 已存在 | `s1/panel/main/MainRightUp.lua` | btnHeroSample 的 `getBtnConf` + `updateHeroSampleBtn` + `InitFunc` 调用均已配好 |
| 已写 | `s1/panel/heroSample/HeroSample.lua` | 面板模板（InitFunc/ReleaseFunc/getBtnConf/refreshUI） |
| 需 FGUI 添加 | `ComMainActivity` 组件 | 新建 `btnHeroSample` 按钮 |
| 需配表 | `DATA_CONST` key 2968 | 加 `{"btnHeroSample", 0}`（0=不参与折叠） |
| 需 FGUI 面板 | `HeroSample` 包的 `test` 组件 | Conf.lua 已注册，comName="test" |

## 完整调用链

```
用户点击 btnHeroSample (ComMainActivity 下)
  → MainRightUp.getBtnConf()["btnHeroSample"].onTouchUp
    → PANEL.create(nil, "HERO_SAMPLE")
      → Conf.lua: ['HERO_SAMPLE'] = {fileName="panel/heroSample/HeroSample.lua", packName="HeroSample", comName="test"}
        → HeroSample.lua clsPanel:InitFunc() 执行
          → 加载 FGUI HeroSample/test 组件
```

## 关键决策

### btnHeroSample 解锁条件

- **选了**: 任务 3007 完成 + 绘英楼建造 → 同时检查两个条件
- **原因**: 任务推动玩家到第三章，绘英楼是系统建筑，建好才解锁功能
- **模式参考**: `btnJoinUnion`（`updateKZActBtn`）— 同样检查建筑 `checkBuildHerohouse()`

```lua
function clsSub:updateHeroSampleBtn()
    local chapterId = TASK_DATA_MGR.getInst():getChapterId()
    local targetChapterId = DATA_NEWBIE_TASK.getChapterIdByType(3007)
    local isTaskDone = chapterId > targetChapterId
    local isBuildDone = FUNCLIB.checkBuildHerohouse()
    setBtnVisible(self, "btnHeroSample", isTaskDone and isBuildDone)
end
```

### 按钮不参与折叠

- **选了**: DATA_CONST 2968 配 `{"btnHeroSample", 0}`，`conf[2]=0`
- **原因**: 0 标记的按钮永远留在主行，不会被挤进 `btnFold` 下拉菜单
- **安全性**: 虽然标记 conf[2]=0 的有 11 个，但同一时间真正可见的只有 3-4 个（其他日常被 `false` 了），不会溢出

### FGUI 不存在时的崩溃保护

`pureSetBtnVisible` 没有判空，如果 FGUI 还没导出按钮，`getWidgetChild` 返回 nil 后 `btn:setVisible()` 直接崩溃：

```lua
function clsSub:updateHeroSampleBtn()
    local btn = self:getMainPanel():getWidgetChild("comActivity", "btnHeroSample")
    if not btn then
        return  -- FGUI 还没导出，先跳过
    end
    -- ... 正常逻辑
end
```

## 可复用模式

### 主界面按钮添加模板（MainRightUp）

```
1. FGUI: ComMainActivity 下新建按钮 btnXxx
2. DATA_CONST 2968: 加 {"btnXxx", 折叠标记}  (0=不折叠, 1=可折叠)
3. getBtnConf(): 注册 onTouchUp 事件
4. InitFunc(): 调用 self:updateXxxBtn()
5. 写 updateXxxBtn(): 判断条件 → setBtnVisible()
6. regEvents(): 在相关数据变化 Hook/事件中刷新按钮
```

### 面板基础模板（PANEL_FULL_SCREEN）

```lua
clsPanel = PANEL_FULL_SCREEN.clsPanel:Inherit()

function clsPanel:InitFunc(closeFunc)
    self._closeFunc = closeFunc
    -- 初始化数据管理器、注册事件
end

function clsPanel:ReleaseFunc()
    -- 清理回调
    if self._closeFunc then self._closeFunc() end
end

function clsPanel:getBtnConf()
    return {
        -- ['btnXxx'] = { onTouchUp = function() ... end },
    }
end
```

## MainRightUp 按钮显隐/折叠机制

### 按钮可见性控制流

```
updateXxxBtn() → setBtnVisible(self, btnName, visible)
  → pureSetBtnVisible(self, btnName, tag)  -- btn:setVisible(tag)
  → updatePanelFold(self)                   -- 重新布局 + 折叠判断
  → updateFoldBtnRP(self)                   -- 红点汇总到 btnFold
```

### 折叠布局规则

- `MAX_SHOW_BTN_CNT = 6`，主行最多显示 5 个按钮 + 1 个 `btnFold`
- `conf[2] == 0` → 永远在主行（"不参与折叠"）
- `conf[2] ≠ 0` → 超出 5 个时，从右到左被挤进 `btnFold` 下拉菜单
- 第三轮清理时只挤 `conf[2] ≠ 0` 的按钮
- 按钮在 `DATA_CONST 2968` 中的顺序决定布局顺序

### initSubPanel 架构

```lua
-- MainUI.lua: initSubPanel()
["RIGHT_UP"] = { cls = MAIN_RIGHT_UP.clsSub }
  → createSubPanel(conf)
    → SUB_PANEL.clsSubPanel:__init__(rootPanel, com, name)
      → regBtn()  -- 读取 getBtnConf() 绑定按钮事件
      → InitFunc()
```

- `self:getMainPanel()` 返回 MainUI panel 实例
- `self:asCom()` 返回该子面板的 FGUI 组件
- `widgetPath = {"comActivity", "btnXxx"}` 从子面板 root com 逐级查找

### 按钮配置表（DATA_CONST 2968）

s1 当前配置：
```
conf[2]=0（不折叠）: btnStore, btnActivity, bthGongMing,
                    btnSeason, btnNewSeason, btnStele, btnSeasonStore,
                    btnAct1038, btnAct1067, btnAct1078, ButtonUStrategy, n38
conf[2]=1（可折叠）: btnJoinUnion, btnTrend, btnAct1006, btnAct1012,
                    ButtonArenaChess, btnGift1003, btnQuestion, btnAct1033,
                    btnStele, btnClassicsPreview, btnAct1051, btnDragon,
                    ButtonUnionCompete
```

多数 conf[2]=0 的按钮日常不可见（false），实际同时可见的 conf[2]=0 仅 3 个左右。

## 注意事项

- `pureSetBtnVisible` 没有判空，FGUI 没导出按钮时会 nil 崩溃
- S1 和 S5 的 MainRightUp 结构相同但细节有差异（S5 有 `btnDragon`、`ButtonUnionCompete`、`btnAct1069` 等 S1 没有）
- Conf.lua 中 `comName = "test"` 是占位名，FGUI 导出时应确保组件名匹配
- 初始化时就该调 `updateHeroSampleBtn`，否则按钮在 `InitFunc` 结束后不会刷新

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `s1/panel/main/MainRightUp.lua` |
| 面板文件 | `s1/panel/heroSample/HeroSample.lua` |
| 面板注册 | `s1/panel/Conf.lua` → `HERO_SAMPLE` |
| 基类-全屏面板 | `base/module/fairyGUI/panel/fullScreenPanel.lua` |
| 基类-子面板 | `base/module/fairyGUI/panel/subPanel.lua` |
| 主界面 | `s1/panel/main/MainUI.lua` |
| autocode 数据 | `autocode/Season/s1/HeroSample.lua` |
| 按钮排序配置 | DATA_CONST key 2968 |

## 后续工作

- [ ] FGUI 导出 `btnHeroSample` 按钮到 `ComMainActivity`
- [ ] DATA_CONST 2968 配表加 `{"btnHeroSample", 0}`
- [ ] 完善 HeroSample.lua 面板内部的 UI 逻辑（列表、奖励、拜师操作等）
