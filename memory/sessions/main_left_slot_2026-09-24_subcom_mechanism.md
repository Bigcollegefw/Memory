---
project: main_left_slot
date: 2026-09-24
seasons: 全赛季通用（含 s1001）· 本次查证 s1/s8
description: Main 左侧任务栏槽位机制：LeftTopComNode + SubComPanel 挂载链/位置三层决定/tryAdaptSize 适配/改位置方法论 + s1 全量占用者表
related_projects:
  - project_scene_menu
  - project_ui_panel_pattern
---

# Main 左侧槽位 SubComPanel (全赛季通用) - 槽位机制全景（纯研究）

## 本次任务
搞清黑山/城池攻占等区域主界面左上角（平时显示 groupTask 任务栏的位置）显示的是什么 UI、位置如何决定、如何适配、想改位置改 FGUI 还是代码。

## 改动文件
无（纯研究，无代码改动）。

## 核心结论

### 槽位机制链路（谁把 groupTask 顶掉的）
```
场景实体(黑山营/城池/关隘/蛮王营/商队/Boss营) 或 活动Mgr(协议驱动)
  → mainUi:tryCreateSubComPanel("LeftTopComNode", 面板名, {...})
  → base/module/fairyGUI/panel/base.lua:148 tryCreateSubComPanel
      needCache=true → SUB_COM_PANEL_POOL.fetch（池，关闭归还复用）
      否则 → PANEL_SUB_COM.create
  → MainUI.lua PANEL_HIDE_TASK 白名单命中 → initLeftSubComPanel(绑btnExchange/btnArrow)
  → updateTaskVis(): 表内任一面板存在 → setControllerIndex("ShowTask", 1)
  → Main 里 groupTask(gear Disp2:ShowTask) 隐藏
  → subComPanel.lua create(): comSubNode:addNativeChild(panel._rootUd) 挂上
```
- MainUI.lua 的 `PANEL_HIDE_TASK`（s8 版 5 行起）：BLACK_LOOK / CITY_RANK / ACT_1017_BATTLE_RANK / ACT_1021_RANK / ACT_1022_BATTLE_RANK / ACT_1015_BATTLE_RANK（updateTopVis 里还见 ACT_1065_BATTLE_RANK，不挂本节点）
- 挂载点 `LeftTopComNode`：Main 包内 0×0 空组件 xy=0,1 · rel→PARENT[Height+Left_Left]，纯"图钉"。**Main 组件有 3 个多语言分支变体（Main / en/Main / vi/Main），各有一份，改它要三处同步**
- `addNativeChild` = 裸 AddChild（GComponent.lua:53），不设坐标，子面板原点=节点位置

### 位置三层决定
1. 锚点节点：Main 包 LeftTopComNode（FGUI 设计器定）
2. 挂载：AddChild 放父节点本地原点 (0,0)（代码，不设坐标）
3. 面板内容：各自 FGUI 组件内内容组件一律 `xy=28,150 · rel→PARENT[Left_Left+Top_Top]`
   → 最终屏幕位置 ≈ (28,151)，与 groupTask (28,141) 是**设计器里手工对齐**的，两者无关联关系

### 适配 tryAdaptSize（base/module/fairyGUI/panel/subComPanel.lua:169-187）
- 设计尺寸 {1280,720}；横屏 dx=rootW-1280-notchH*2, dy=rootH-720；竖屏宽高转置
- `getOriSize` 缓存首次尺寸（=导出设计尺寸）作基准，每次从原尺寸加差值，防旋转累积误差
- `regAdaptEvent` 注册 HOOK.HookType.OnScreenSizeChange 重适配
- 撑大后不跑偏：内容锚左上不动，背景 bgTaskbar rel→PARENT[Width+Height] 吃掉多余空间
- notchH 来自 FUNCLIB.getNotchResolutionHeight（funclib.lua:777，iOS iPhoneX 系/Android 原生桥）
- 不用 makeFullScreen：SubComPanel 不是 GRoot 直接子节点，挂 Main 内部节点下，自己算差值 setSize

### 改位置决策（用户问"改 FGUI 还是代码"的答案）
| 需求 | 做法 | 坑 |
|---|---|---|
| 挪某活动面板内容 | FGUI 改该面板内容组件 xy/rel（MainSp 或活动包） | 代码零改动（代码从不设内容位置） |
| 挪整个槽位（所有面板跟动） | FGUI 改 Main 包 LeftTopComNode | ① Main/en/Main/vi/Main 三分支同步 ② groupTask 不跟随，独立锚 (28,141) |
| 运行时动态换位置 | 代码 setXY，或 FGUI 做 XY 齿轮+控制器、代码只 setControllerIndex（项目惯用） | 范例：comAct1015 的 area[cn,zh,vi,th,en,kr,jp] 控制器，n99 gear=XY:area |
| 新活动 HUD 放别处 | 换 tryCreateSubComPanel 第一个参数的挂载点名 | 范例：Act1015Tip 挂 Main 顶部中间 Act1015TipNode(xy=640,120)，用 addChild |

## s1 全量占用者表（7 调用点 / 6 面板）
| 面板名 | 创建者 | Lua | FGUI 包·组件 | 标题 |
|---|---|---|---|---|
| BLACK_LOOK | module/scene/entity/blackCamp.lua:254 | panel/blackMountain/BlackLook.lua | MainSp · Main → comBlackMountain | 共讨黑山 |
| CITY_RANK | entity/npcCity.lua:242 + entity/npcGate.lua:465（双实体共用） | panel/city/CityRank.lua | MainSp · MainCity → comCityRank | 攻城略地 |
| ACT_1015_BATTLE_RANK | panel/activity/act1015/Act1015Mgr.lua:21（协议驱动） | panel/activity/act1015/Act1015BattleRank.lua | MainSp · MainAct1015 → comAct1015 | 兵临城下 |
| ACT_1017_BATTLE_RANK | entity/activity/act1017/manwangCamp.lua:85 | panel/activity/act1017/ActBattleRank.lua | Act1017 · RankPoint → comCityRank | 蛮王之乱 |
| ACT_1021_RANK | entity/activity/act1021/tradeCaravan.lua:148 | panel/activity/act1021/Act1021Rank.lua | Act1021 · RankPoint → comCityRank | 古道护商 |
| ACT_1022_BATTLE_RANK | entity/activity/act1022/bossCamp.lua:163 | panel/activity/act1022/ActBattleRank.lua | Act1022 · Main → Main | 诛凶殄逆 |

## 可复用模式
- 六面板完全同构：内容组件 xy=28,150 rel 左上 + `OpenClose[开,关]` 控制器 + btnArrow(折叠) + btnRank(收起态小按钮62x60) + btnExchange(多面板互切, updateTopSubComVis 排序)
- 触发两类：场景实体驱动（进区域实体自建）vs 协议驱动（活动Mgr）
- 包归属两类：MainSp（Main 伴生包，黑山/城池/兵临城下）vs 活动独立包（Act1017/1021/1022）
- needCache=true 全体——回池不销毁，重进秒出
- Act1017/1021 内容组件直接复用命名 comCityRank（从城池面板抄的模板）

## 注意事项
- 改 FGUI 后 .claude/fgui_hierarchy/ 索引是导出产物，需重跑导出工具
- MainSp 包的 Main/MainCity/MainAct1015 无多语言分支变体（语言差异走组件内 area 控制器齿轮）；Main 包的 Main 有 3 分支
- Act1015 兵临城下同一活动有两个 UI：左侧槽位 ACT_1015_BATTLE_RANK（MainAct1015）+ 顶部中间 Act1015Tip（Main 包 Act1015TipNode，倒计时/积分），别混淆

## 关联文件
| 角色 | 路径 |
|------|------|
| 槽位显隐 | s*/panel/main/MainUI.lua（PANEL_HIDE_TASK / updateTaskVis / initLeftSubComPanel） |
| SubComPanel 基类 | base/module/fairyGUI/panel/subComPanel.lua（create/tryAdaptSize） |
| 面板入口基类 | base/module/fairyGUI/panel/base.lua:148 tryCreateSubComPanel |
| 池 | base/module/cachePool/subComPanelPool.lua |
| 面板注册 | s*/panel/Conf.lua |
| FGUI 层级 | .claude/fgui_hierarchy/Main.md（LeftTopComNode 在 3 个 Main 变体内）、MainSp.md、Act1017.md、Act1021.md、Act1022.md |
