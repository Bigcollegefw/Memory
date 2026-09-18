---
project: richtext_link_tip
date: 2026-08-05
seasons: s1~s9 + s1001 通用（机制在 base 层）
description: 武将卡 n220 骁魂倒计时富文本"下划线点击弹描述 tip"，摸清富文本 link 系统 + FGUI 触摸事件机制 + comCard/rangeTouch 覆盖层命中拦截
related_projects:
  - project_hero
  - project_ui_panel_pattern
---

# 富文本 link 点击弹 tip (全赛季通用) - 骁魂倒计时点击 + FGUI 触摸事件机制全解

## 本次任务

- 武将卡 n220（骁魂复活倒计时）显示"骁魂 2:50:59"，要"骁魂"两字带下划线、点击弹 TIPS_NORMAL_DETAIL 描述，时间部分不可点
- 由此深入摸清：富文本 link 系统、FGUI 触摸事件三阶段、onClick vs onClickLink、CaptureTouch、comCard vs rangeTouch 覆盖层命中拦截

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `base/module/node/fguiNode/GRichTextField.lua` | FUNC_TBL[2] 加 `bDown` 方向参数（往下弹，默认往上兼容）；曾加 `registClickLinkTipDown` 方法（后证实多余可删） |
| 改 | `s7/module/uifunclib.lua` | `setHeroCard` 的 `showRebirth` 分支：n220 setText + setTouchBeginFunc/setTouchUpFunc(StopPropagation) 拦截冒泡 |
| 改 | `s7/panel/hero/HeroList.lua` | `updateMayunluRebirthCd`：timerLabel 同上 |
| 改 | `autocode/Language/CN/3.lua` | 38519 改 `[url={f=2,560110,300,false,true}][color=#e0b866]骁魂[/color][/url] %s`（第5参 bDown=true 往下弹） |
| FGUI | n220 节点 | TextField → RichTextField（必须，TextField 不支持部分文字下划线/点击） |

## 核心知识

### 一、富文本 link 系统（GRichTextField.lua）

配表语法（策划在语言包/技能表直接写）：
```
[url={f=功能号,参数...}][color=#e0b866]骁魂[/color][/url]
```
- `f` 功能号 = `FUNC_TBL` 下标（程序写死，GRichTextField.lua:17）：
  - `f=2` 弹 TIPS_NORMAL_DETAIL 普通描述 ← 最常用
  - `f=1` 打开问答 url；`f=3` 打开外链；`f=4/5` 弹 STRATEGY_DETAIL 策略；`f=6` 跳世界坐标
- `[color=]` 显示样式；`[url=]` 点击行为
- 策划可控：功能号、语言ID、宽度、isAttachParent、bDown（方向）。**位置 x/y 由代码算**，策划配不了坐标

关键 API：
- `registClickLinkCommonFunc()`：注册 onClickLink，解析 `{f=...}` 走 FUNC_TBL（GRichTextField.lua:81）
- ⚠️ **`getWidgetChild` 对 RichText 自动注册 registClickLinkCommonFunc**（GComponent.lua:40-42）！富文本子节点第一次 getWidgetChild 就自动能弹 tip，**不用手动调**。手动调是重复注册（onClickLink:Set 覆盖，多余但无害）
- 富文本 link **默认带下划线**（linkUnderline 默认 true），`setLinkUnderLine(true)` 多余
- 旧踩坑：曾以为"删 registClickLinkCommonFunc 仍弹 tip 是节点池化复用残留"，**实际真相是 getWidgetChild 自动注册**

### 二、FGUI 触摸事件机制（base.lua）

三阶段（一次点击产生一串）：
```
onTouchBegin(按下) → onTouchEnd(抬起) → onClick(合成点击)
```
API 映射（**名字误导，务必记住**）：
| API | 实际事件 | 证据 |
|-----|---------|------|
| `setTouchBeginFunc` | onTouchBegin | base.lua:90 |
| `setTouchEndFunc` | onTouchEnd | base.lua:98 |
| `setTouchUpFunc` | **onClick**（不是 onTouchEnd！） | base.lua:107 `onClick:Set` |

事件关系：
- `onClick`：所有节点都有，按下+抬起触发，冒泡
- `onClickLink`：**只有富文本**有，点 `[url=]` 区域才触发；点普通文字不触发
- **onClickLink 和 onClick 是两个独立事件，各自冒泡**。点 link 时两个都触发
- `StopPropagation()` 只挡**当前这个事件**的冒泡，挡不住另一个事件
- `context:CaptureTouch()`：在 onTouchBegin 调用，捕获整个触摸序列（后续 move/end/click 归捕获者）。**但不阻止 onClickLink 触发**

### 三、comCard vs rangeTouch 覆盖层（命中拦截，重点）

FGUI 命中规则：从上层往下找第一个 touchable 且包含点击点的节点；**子节点列表越靠后 = zorder 越高 = 越在上层**。

| | 编队槽位卡 comCard | 部署列表卡 ComDeployHeroCard |
|---|---|---|
| FGUI 组件有 rangeTouch? | **没有**，comCard 本身可点 | **有**（SetTroops.md:724，Graph 153x242，在 comCard 之上） |
| Lua 绑谁 | `comCard:setTouchBeginFunc` | `rangeTouch:setTouchBeginFunc`（TroopEdit.lua:2422） |
| n220 能被点中? | 能（子树上层无遮挡）→ onClickLink 触发 → **能弹 tip** | **不能**（被 rangeTouch 覆盖层抢命中）→ **不能弹 tip** |

rangeTouch 设计原因：显示(comCard)与交互分离（comCard 是通用组件不能塞场景逻辑）、精确控制可交互区域、给拖拽稳定单一触摸源、避开 btnDetail。卡上想独立被点的元素（如 btnDetail）必须排在 rangeTouch **之后（上层）**。

⚠️ **s8 部署卡骁魂点不到的根因**：n220 留在 comCard 内（最下层），被 rangeTouch 压住。**StopPropagation 没用**（问题在命中不在冒泡）。解法是 FGUI 层面把骁魂提到 rangeTouch 之上，Lua 改不了节点层级。

## 可复用模式

### 模式A：富文本下划线词点击弹普通描述 tip（最简）
1. FGUI 节点是 RichTextField
2. 配表：`[url={f=2,语言ID,宽度,false}][color=颜色]词[/color][/url]`（往下弹加第5参 `true`）
3. Lua：`节点:getWidgetChild(...)` 即自动注册弹 tip，**无需手动调 registClickLinkCommonFunc**

### 模式B：富文本在带 CaptureTouch 的父容器内（如编队卡 comCard）
父容器 onClick 会跳转/拦截，需补两行拦冒泡（弹 tip 靠自动注册，拦冒泡靠手动）：
```lua
n220:setTextById(38519, FUNCLIB.ConvertSecondToHMS(leftSec))
n220:setTouchBeginFunc(function(c) c:StopPropagation() end)  -- 防 comCard CaptureTouch 抢点击
n220:setTouchUpFunc(function(c) c:StopPropagation() end)     -- 防 comCard onClick 跳 heroCamp
```

### 模式C：富文本点不到（排查）
查 FGUI 层级，看有没有 rangeTouch/Graph 之类 touchable 覆盖层挡在富文本上面。若有 → 命中层面拦截，StopPropagation 无效，须 FGUI 调层级。

## 关键决策

### TextField vs RichTextField
- 选 RichTextField。TextField 只能整行下划线（setUnderLineEnabled），不支持部分文字下划线/点击、无 onClickLink
- `ubb="true"` ≠ 富文本：`<text ubb>` 还是普通文本，只解析显示标签（color），`[url=]` 点不动。富文本是 `<richtext>`

### FUNC_TBL[2] 方向参数化（消除重复）
- 选：FUNC_TBL[2] 加 `bDown` 参数（第5位，isAttachParent 后），默认 nil=往上（兼容旧配表），配表传 true=往下
- 不选：单独 registClickLinkTipDown 方法（方向逻辑和 FUNC_TBL[2] 重复）。后证实 registClickLinkTipDown 多余（getWidgetChild 自动注册），可删

### onClickLink 里 StopPropagation 为何无效
- onClickLink 和 onClick 是两个事件，StopPropagation 挡不了父级 onClick
- 且 comCard 在 onTouchBegin 就 CaptureTouch 抢走触摸序列，必须 setTouchBeginFunc 阶段就拦

## 注意事项 / 踩坑

- `setTouchUpFunc` 名字像 touchEnd，实际是 **onClick**。setTouchBeginFunc 是 onTouchBegin。别混淆
- 富文本 link 默认带下划线，`setLinkUnderLine(true)` 多余
- `registClickLinkCommonFunc` 不用手动调（getWidgetChild 自动注册），手动调是覆盖式重复
- s8 部署卡（ComDeployHeroCard，SetTroops 包 `rn67ipkfn3`）和编队卡（comCard）是不同组件，一个有 rangeTouch 一个没有，导致骁魂在编队卡能点、部署卡不能点。**不是 Lua 写法不一致，是 FGUI 组件结构不一致**
- Tip 位置由 `FUNC_TBL[2]`（GRichTextField.lua:21）算（基于被点富文本 + 点击位置 + 屏幕边界自适应），策划只能配宽度和 isAttachParent，配不了坐标
- n220 在 setHeroCard（showRebirth 分支）和 HeroList.updateMayunluRebirthCd 两处都有，改一处别忘另一处

## 关联文件

| 角色 | 路径 |
|------|------|
| 富文本基类（FUNC_TBL/registClickLinkCommonFunc） | `base/module/node/fguiNode/GRichTextField.lua` |
| 文本基类（setUnderLineEnabled） | `base/module/node/fguiNode/GTextField.lua` |
| 节点基类（setTouchUpFunc=onClick/CaptureTouch） | `base/module/node/fguiNode/base.lua` |
| **getWidgetChild 自动注册富文本** | `base/module/node/fguiNode/GComponent.lua:40-42` |
| TIPS_NORMAL_DETAIL（create/adjustPos） | `s*/module/tips/NormalDetail.lua` |
| 武将卡渲染（n220 在 setHeroCard showRebirth） | `s*/module/uifunclib.lua` |
| 编队卡 touch（comCard CaptureTouch） | `s*/panel/troop/TroopEdit.lua:1795` |
| 部署卡 touch（rangeTouch CaptureTouch） | `s8/panel/troop/TroopEdit.lua:2422` |
| 配表（语言包，[url=] 标签） | `autocode/Language/CN/*.lua`、`autocode/Skill.lua` |
| FGUI 层级（ComDeployHeroCard） | `.claude/fgui_hierarchy/SetTroops.md:720` |

## 后续工作

- [ ] GRichTextField.lua 的 registClickLinkTipDown 方法如已无调用方可删
- [ ] HeroList / 其他赛季的 n220 同步确认（showRebirth 逻辑跨赛季）
