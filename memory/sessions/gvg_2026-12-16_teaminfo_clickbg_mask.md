---
project: gvg
date: 2026-12-16
seasons: 改动仅 s5；机制为 base 层全赛季通用
description: GVGTeamInfo 弹窗点外关闭只在屏幕边缘生效——根因 getBtnConf 漏绑 clickbg，基类 modalLayer 只在组件范围外收到点击
related_projects:
  - project_gvg
  - project_fgui_event_context
---

# GVG 局外 战队详情弹窗 点外关闭失效 (改动仅 s5) - clickbg 漏绑

## 本次任务
GVGTeamInfo（战队创建/详情二合一弹窗，`PANEL_WINDOW.clsPanel:Inherit()`）点弹窗外部**只有屏幕左右边缘能关**、组件范围内弹窗外区域点了没反应。排查根因，用户在 s5 补绑 `clickbg`。

## 现象
- 1360 宽屏截图，弹窗居中；只有左右各约 70px 的边缘点击能关，弹窗与边缘之间的区域无反应。
- 背景模糊覆盖整屏。模糊是 `BLUR_MGR` 屏幕后处理，与组件尺寸无关——**不能拿"模糊全覆盖"推断"点外关闭也全覆盖"**。

## 根因：完整调用链

**创建**（入口 `s5/panel/gvg/GVGTeamPage.lua:462` DETAIL / `:745` CREATE、`GVGHomePage.lua:403` CREATE，均 `PANEL.create(nil, "GVG_TEAM_INFO", ...)`）：
```
Conf.lua:1233   {fileName="panel/gvg/GVGTeamInfo.lua", packName="GVGLeagueTeam", comName="GVGTeamInfo"}
                无 notBlur / notMaskTouch / modalType
 → windowPanel.lua:16   fetchFguiObj   BLUR_MGR.addPanel(self, true)      整屏模糊
 → windowPanel.lua:58   onInit         self:center(true)                 只居中不拉伸 → 组件保持设计尺寸 1280x720
 → windowPanel.lua:250  tryDoMaskModal 建 modalLayer：
        :256 rootW,rootH = GRoot.inst.width/height
        :258 createGraph → :261 drawRect(rootW, rootH)                   GRoot 全屏
        :290 setTouchEffect(closeSound or 10043) → :291 setTouchUpFunc(self:close())
        :307 self._parent:addChild(modalLayer)                           加在面板之前 = 压在面板之下
 → base.lua:85   regBtn 遍历 getBtnConf()，逐个 btn:setTouchUpFunc(conf.onTouchUp)（:101）
                 找不到的 print "xxx:not found"（:107）；base 层不自动绑 clickbg（grep base/ 零命中）
                 GVGTeamInfo 原列表：close / btnClose / btnEditFlag / btnCreate / btnAction / btnContactLeader —— 无 clickbg
```

**点击堆叠（下→上）**：
```
modalLayer           基类建，GRoot 全屏，绑 close，touchEffect 10043        ← 唯一能关的层
 └ GVGTeamInfo 组件   1280x720 居中（center 不拉伸）
    ├ bgCommon        背景组件（n900_gvg，含 bg1 1620x600 / title / close）
    ├ clickbg         Graph 1280x720 rel→PARENT[Width+Height]（n920_gvg）   ← 可触摸、无回调 → 吞点击
    ├ maskBlockTouch  Graph 910x570（n922_gvg）                             ← 弹窗本体挡点击（正确行为）
    └ btnClose / 内容
```

- **边缘能关**：屏比 16:9 宽 → GRoot 宽 > 1280 → 居中的 1280 宽组件左右留空隙，空隙里只剩 modalLayer。
- **中间不能关**：被 `clickbg` 吃掉，没回调。
- 截图验证：弹窗 `n7` 设计 910 宽 ≈ 截图 870px → 缩放 ≈0.956 → 组件 1280 ≈ 1224px 居中于 1360 → 左右各 ≈68px 空隙，与红框 10~80 / 1272~1340 吻合；720 高方向撑满，所以上下没红框。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | s5/panel/gvg/GVGTeamInfo.lua | `getBtnConf` 末尾（:161）加 `["clickbg"] = { onTouchUp = function() self:close() end }` |

## 关键决策
### 按项目惯例在面板 getBtnConf 里绑，不动基类
- **选了**: 面板 `getBtnConf` 加 `clickbg` 项
- **原因**: 全项目带 clickbg 的弹窗都这样写（s1/panel/DefendDetail.lua:584、CastleDefendDetail、FightDefendDetail、s7 Act1065ForceDetail.lua:73、Act1022 ForceDetail、CreateBounty、WaterFortDetail），base 层不兜底是既定约定
- **没选**: 改 windowPanel 基类自动绑 clickbg（影响全项目，越权）；删组件里的 clickbg 让点击穿透到 modalLayer（改 UI 资源，且 clickbg 是策划交付的标准件）

### 不加 touchEffect
- **选了**: 只 `onTouchUp`，与其他弹窗一致
- **说明**: modalLayer 关闭带 `setTouchEffect(10043)`，`setTouchUpFunc` 默认触音是另一个 id → 中间点关与边缘点关音效不同。`base.lua:103` 支持 `conf.touchEffect`，想一致可加 `touchEffect = 10043`。项目其他弹窗都没加，属既有不一致，非本次引入。

## 可复用模式
**PANEL_WINDOW 弹窗"点外关闭"是两层（base 层，全赛季通用）**：
1. 基类 `modalLayer`：GRoot 全屏、自动建（`modalType=NOT_MASK` 或 `notMaskTouch` 时不建/不绑）、自动绑 close、压在面板之下。
2. 组件内 `clickbg`：策划放在组件里的 Graph，尺寸=组件设计尺寸（常见 1280x720，`rel→PARENT[Width+Height]` 只跟父组件不跟 GRoot），**必须面板 `getBtnConf` 自己绑**：
   ```lua
   ["clickbg"] = {
       onTouchUp = function()
           self:close()
       end,
   },
   ```
3. 弹窗本体区域靠 `maskBlockTouch`（或内容控件）挡住 clickbg。

**排查口诀**：点弹窗外**只有屏幕边缘能关** = 组件内 clickbg 没绑；**边缘也不能关** = modalLayer 被关（Conf 写了 `notMaskTouch` 或 `modalType=NOT_MASK`）。
**新接 PANEL_WINDOW 弹窗 checklist**：层级导出里有 `clickbg` / `maskBlockTouch` 节点 → 必须在 getBtnConf 绑 clickbg → 跑起来看 log 有没有 `clickbg:not found`。
**快速测法**：`center(true)` 不拉伸，宽屏下组件左右必露出 modalLayer 的边——"边缘能关、中间不能关"就是 clickbg 没绑的指纹。

## 注意事项
- `onInit` 的 `center(true)` 只居中不拉伸：PANEL_WINDOW 弹窗保持设计尺寸，宽屏下左右必有 modalLayer 露出的边。
- 模糊全覆盖 ≠ 点击接收全覆盖（BLUR_MGR 是屏幕后处理）。
- clickbg 与 modalLayer 上下两层、不重叠命中，绑 clickbg 后一次点击不会触发两次 close。
- GVGTeamInfo.lua 在 8 个赛季都有副本（s1/s3/s5/s6/s7/s8/s9/s1001），截至 2026-12-16 仅 s5 绑了 clickbg，其余 7 个副本未绑（按惯例用户自行合并）。
- 本次为静态核对（名字/层级/绑定链/惯例对照），未进游戏验证。

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s5/panel/gvg/GVGTeamInfo.lua |
| 基类 PANEL_WINDOW | base/module/fairyGUI/panel/windowPanel.lua（fetchFguiObj:9 模糊 / onInit:55 居中 / tryDoMaskModal:250 全屏 mask / tryRegQuitButton:121 只绑 Common/ConfirmBg* 的 close 和 Btn_Special_Close） |
| 基类 PANEL.clsPanel | base/module/fairyGUI/panel/base.lua（regBtn:85 消费 getBtnConf / isNotModal:234） |
| 模块注册 | base/global.lua:62 `PANEL_WINDOW → base/module/fairyGUI/panel/windowPanel.lua`（lazy） |
| 面板注册 | s5/panel/Conf.lua:1233 `GVG_TEAM_INFO` |
| 入口 | s5/panel/gvg/GVGTeamPage.lua:462(DETAIL)/:745(CREATE)、GVGHomePage.lua:403(CREATE)、GVGFlagPicker.lua:50(getPanel 取回传 onFlagPicked) |
| FGUI 组件 | GVGLeagueTeam/GVGTeamInfo（t00006，1280x720；`clickbg` n920_gvg / `maskBlockTouch` n922_gvg / `bgCommon` n900_gvg） |
| 惯例参照 | s1/panel/DefendDetail.lua:584、s7/panel/activity/act1065/Act1065ForceDetail.lua:73 |
| 记忆 | [.claude/fgui_hierarchy/GVGLeagueTeam.md](../../../fgui_hierarchy/GVGLeagueTeam.md) |

## 已核实事实
- 其余 7 个赛季的 GVGTeamInfo.lua 副本未绑 clickbg（grep 全季仅 s5:161 命中）。是否同步属用户合并决策。
