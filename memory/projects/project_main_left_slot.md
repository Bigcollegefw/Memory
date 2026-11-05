# Main 左侧槽位 SubComPanel (全赛季通用, 含 s1001)

> 主界面左上角任务栏槽位（Main 的 groupTask 位置）的占用机制。黑山/城池/兵临城下/蛮王之乱/古道护商/诛凶殄逆等区域 HUD 都挂这里。核心：**LeftTopComNode 图钉 + PANEL_HIDE_TASK 白名单 + SubComPanel 自适配**。

## 架构总览

```
触发（两类）
├── 场景实体：blackCamp(黑山) npcCity/npcGate(城池/关隘) manwangCamp tradeCaravan bossCamp
└── 活动Mgr：Act1015Mgr（协议驱动）
      ↓ mainUi:tryCreateSubComPanel("LeftTopComNode", 面板名, args)
base/module/fairyGUI/panel/base.lua:148
      ↓ needCache=true → SUB_COM_PANEL_POOL 池取还；false → PANEL_SUB_COM.create
s*/panel/main/MainUI.lua
      ├─ PANEL_HIDE_TASK 命中 → initLeftSubComPanel（绑 btnExchange/btnArrow）
      └─ updateTaskVis → setControllerIndex("ShowTask",1) → groupTask 隐藏
base/module/fairyGUI/panel/subComPanel.lua create()
      └─ comSubNode:addNativeChild(panel._rootUd)  ← 裸 AddChild，位置=节点原点
```

## 面板速查（s1 实测，其他赛季同构）

| 面板名 | Lua | FGUI 包·组件 | 标题 | 触发 |
|---|---|---|---|---|
| BLACK_LOOK | panel/blackMountain/BlackLook.lua | MainSp · Main | 共讨黑山 | 黑山军营寨实体 |
| CITY_RANK | panel/city/CityRank.lua | MainSp · MainCity | 攻城略地 | 城池+关隘双实体 |
| ACT_1015_BATTLE_RANK | panel/activity/act1015/Act1015BattleRank.lua | MainSp · MainAct1015 | 兵临城下 | Act1015Mgr 协议 |
| ACT_1017_BATTLE_RANK | panel/activity/act1017/ActBattleRank.lua | Act1017 · RankPoint | 蛮王之乱 | 蛮王营实体 |
| ACT_1021_RANK | panel/activity/act1021/Act1021Rank.lua | Act1021 · RankPoint | 古道护商 | 商队实体 |
| ACT_1022_BATTLE_RANK | panel/activity/act1022/ActBattleRank.lua | Act1022 · Main | 诛凶殄逆 | Boss营地实体 |

全部 `needCache = true`。新活动接左侧 HUD：Conf.lua 注册 → 实体或 Mgr 调 tryCreateSubComPanel → MainUI 的 PANEL_HIDE_TASK 表加名字 → FGUI 内容组件照抄同构（xy=28,150 rel 左上 + OpenClose 控制器 + btnArrow/btnRank/btnExchange）。

## 位置与适配

- **位置三层**：Main 包 LeftTopComNode（xy=0,1 · 0×0 · rel→PARENT[Height+Left_Left]，纯图钉）→ AddChild 原点 → 内容组件 xy=28,150 rel→PARENT[Left_Left+Top_Top]。与 groupTask(28,141) 是设计器手工对齐，**无关联关系、互不跟随**
- **适配**：subComPanel.lua tryAdaptSize——设计尺寸 1280×720，dx/dy = GRoot尺寸 - 设计尺寸 - notch*2（竖屏转置），setSize(原始尺寸+差值)；getOriSize 缓存基准防旋转累积；监听 OnScreenSizeChange 重跑。背景 rel→Width+Height 吃多余空间，内容锚左上不动
- **Main 包 Main 组件有 3 个多语言分支**（Main / en/Main / vi/Main），LeftTopComNode 各一份，改槽位三处同步；MainSp 的组件无分支（语言差异走 area 控制器齿轮，范例 comAct1015 的 gear=XY:area）
- **改位置决策**：静态挪→FGUI（挪内容改 MainSp/活动包组件；挪槽位改 Main 包且注意 groupTask 不跟随）；动态挪→代码 setXY 或 FGUI XY 齿轮+控制器切档

## 注意事项
- Act1015 同活动双 UI：左侧槽位 ACT_1015_BATTLE_RANK + 顶部中间 Act1015Tip（Main 包 Act1015TipNode xy=640,120，用 addChild 非 addNativeChild），勿混淆
- Act1017/1021 内容组件复用命名 comCityRank（城池面板模板衍生）
- 改 FGUI 后 .claude/fgui_hierarchy/ 需重跑导出

## 相关会话
- [main_left_slot_2026-09-24_subcom_mechanism.md](../sessions/main_left_slot_2026-09-24_subcom_mechanism.md) — 槽位机制全景：挂载链/位置三层/适配原理/改位置决策树 + s1 全量占用者表（纯研究）
