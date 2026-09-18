---
project: act1105_fishing
date: 2026-09-18
seasons: s1~s9+s1001 全已同步（会话内直接改 s9 与 s1，其余赛季用户自行同步，2026-09-18 grep 核实八字节一致）
description: 三修：①上钩动画被陈旧fallTimer打断→onBite清未决timer ②点按得分超上限→照长按路径math.min夹紧 ③点按/拉杆特效改addEffectGoMulti多实例连点不打断（UI锚点Graph转ComBtnEffect组件）
related_projects:
  - project_act1105_fishing
  - project_fgui_package
---

# 钓鱼 Act1105 (s1~s1001) - 上钩打断修复 + 点按得分夹紧 + 特效多实例改造

## 本次任务
三个独立 bug/需求：①抛竿后快咬（1.5~2.0s 区间）时上钩动画播一回被顶成 idle；②改大 Const[9] 点按进度后"每次移动累计进度上限"限制不住（日志 dirScore=120 超限一倍）；③点按特效要"每发完整播完、连点不打断前一个"，拉杆特效与点按共锚点需一并处理。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | s9/panel/activity/act1105/Act1105Game.lua | onBite 开头清未决 _spineFallTimer（本会话直接改的只有 s9） |
| 修改 | s1/panel/activity/act1105/Act1105Game.lua | ①onReelTap 点按得分 math.min 夹 MOVE_SCORE_CAP（gain≤0 早退）②TAP_EFF_NODE 映射表+playBtnEffect TAP 分支走 addEffectGoMulti ③onLaGanTap 拉杆特效 addEffectGo→addEffectGoMulti ④clearAllBtnEffects 删锚点 tryRemoveEffectGo（multi 不占节点自身槽位） |
| UI | Act1105 包 | btnEffectRight/btnEffectLeft 由裸 Graph 改为 ComBtnEffect 组件实例（壳 Component 内含 Graph@0,0，xy 不变 1169,620/123,620，z 序仍在 btnPause 与 btnLaGan 之间） |

## 关键决策

### 1. 上钩被打断：未决 fallTimer 跨状态存活
- **根因**: `playSpine("paogan", false, "idle", 2)` 注册 _spineFallTimer 在 t=2.0s 无条件回落 idle；咬钩随机 1.5~5.0s，落在 1.5~2.0s（≈14% 概率）时 onBite 已播 shanggou 循环，2.0s 陈旧回调把 shanggou 顶成 idle。playSpine 循环分支不清 fallTimer（只有单次+fallback 分支清旧的），onBite 也没清。pauseGame 当时已补过同款清理但漏了 onBite 这条状态跳转路
- **修法**: onBite 开头照 pauseGame 同款 remove _spineFallTimer
- **为什么"后面一切正常"**: _state 状态机/QTE/得分全与 spine 表现层解耦，timer 只污染动画
- **教训**: 单次动画的 fallback onceTimer 是"未决回调"，所有状态跳转函数都要考虑清（轮询型守卫清单漏新状态的同类问题 09-04 也出过）

### 2. 点按得分超上限：点按路径裸加没夹紧
- **根因**: 长按 updateHoldScore 有 `math.min(rate*dt, cap - dirScore)`，点按 onReelTap 是 `dirScore + gain` 裸加；且力竭判定在下一帧 updateFishDirState 才跑，日志看到的 120 已是越限值。危害不止显示：addProgress 把 120 全额加进真实进度=一发双倍分
- **为什么原来不炸**: 原配置 点按12/上限60 整除，5 发正好 60 永不越限；Const[9] 改 120 后一发 2 倍，结构性缺陷显形
- **修法**: 照长按同款 `math.min(TAP_PROGRESS, cap - dirScore)` + gain≤0 早退；键盘路径走同一函数一并修好

### 3. 特效多实例：addEffectGo 换 addEffectGoMulti（项目现成模式）
- **选了**: `UI_FUNCLIB.addEffectGoMulti(panel, 锚点Component, effId)`——神兽系统 s2~s9 全在用（GodBeastUp/GodBeastCamp/DonateExp）。每次调用新建临时 Graph 子节点+新 prefab 实例，LastSec 到点 graph:release() 自杀，多实例同屏互不打断
- **没选 A**: addEffectGo + checkExist/checkSameId（同 ID 在播早退不打断）——曾作为过渡方案，语义是"播完再开新的、窗口期内点按无反馈"，不满足"每发都有反馈"
- **硬约束（选型关键）**: 锚点必须是 **Component**。addEffectGoMulti 内部 `parent:addChild(graph)`，封装层只有 clsGComponent 实现 addNativeChild（GComponent.lua:53），Graph 走基类 `assert(false)`（fguiNode/base.lua:80）。项目惯例：单实例特效锚=Graph（data=uiEffect= 标记），多实例锚=Component（神兽 eff12303/eff12304）
- **拉杆特效必须跟着换**: LA_GAN 原用 addEffectGo=替换节点自身 displayObject（SetNativeObject 机制，Graph 专属）；锚点转 Component 后该路径不可用（Component 的 displayObject 是装子节点的容器）。改 multi 后根治了"提杆后第一发右侧点按顶掉 0.9s 拉杆特效"的老问题（两者变成同锚点下独立子实例）

### 4. UI 命名反转坑
- btnLeft 在屏幕**右**侧(1093,544)、btnRight 在**左**侧(49,544)；UI 锚点按屏幕方位命名 → `TAP_EFF_NODE = { btnLeft = "btnEffectRight", btnRight = "btnEffectLeft" }` 映射表显式记录，防后人踩

### 5. 音效零损失核实
- Effect.lua 12419/12421 只有 LastSec+Path 无 Sound 字段 → addEffectGo 的 tryPlayEffectSound 本来就早退（现状无音效），addEffectGoMulti 不播音效无损失。要配音效需业务自己播（神兽 GodBeastUp.lua:39 是单独 WWISE playEffectById，非特效表配置）

## 可复用模式

### FGUI UI 特效单实例 vs 多实例选型
| | addEffectGo | addEffectGoMulti |
|---|---|---|
| 锚点类型 | Graph | **Component**（addChild 需要容器） |
| 实例 | 节点自身 displayObject 被 GoWrapper 替换，单槽位，重播=释放旧换新（打断） | 每次新建子 Graph+新实例，LastSec 自杀 |
| 连点 | 打断（或 checkExist+checkSameId 早退=窗口期无反馈） | 每发独立完整播完、可叠屏 |
| 音效 | 内置 tryPlayEffectSound（按特效表 Sound 配置） | 无，需业务自己播 |
| 典型用户 | 常驻/切场景特效（Act1105 HOLD 长按 12418） | 连击/点击爆发特效（神兽升级、Act1105 点按 12419/拉杆 12421） |

### 特效 GO 在场景中的挂载链（追问原理时用）
```
UI Panel 树（FGUI Stage/GRoot 下）
└─ 锚点 Component 实例的 Container GO
   └─ "GoWrapper"（GoWrapper 构造自建 GO, GoWrapper.cs:44）
      └─ 特效 prefab 实例（SetWrapTarget 里 SetParent(cachedTransform), GoWrapper.cs:97）
```
- createPrefab(nil,...) 的 GameObject.Instantiate 无父出生在场景根，同帧被 SetWrapTarget 挂走
- 面板销毁=整树销毁=多实例自动清理不泄漏（GoWrapper.Dispose 还显式 Destroy target）
- 遮挡关系由 FGUI 显示列表 renderingOrder 决定（同步到 Renderer.sortingOrder），与 Scene 树位置无关
- SetGoLayers 把特效子孙 layer 全刷成 UI 层由 StageCamera 渲染

### HOLD 长按特效行为（本次未动，现状）
- updateHoldFeedback 边沿触发（_holdActive 门）：按住正确侧过预警期播一次 12418(1.5s) 挂按钮内部 effectPoint；松手/按错/换向/力竭 falling edge clearBtnEffects 立即清
- 现状：按住超 1.5s 特效 LastSec 自灭但得分继续（松手再按重播）；提示按钮长按（_tipHold）不播按钮特效
- 与点按特效玩法互斥（hold 型方向点按被 guard 拦、tap 型进不了 holding 条件），节点也不同，不会同屏

## 注意事项
- **锚点转 Component 后 addEffectGo 是坏路径**（替换容器 displayObject）——查旧代码调用时注意
- ComBtnEffect 定义内 Graph 显示名都叫 btnEffectRight（共享定义），getWidgetChild("btnEffectLeft") 按 Game 直接子节点解析取外层组件，不受影响
- clearAllBtnEffects 的 tryRemoveEffectGo 只清"节点自身"槽位，管不到 multi 子实例（自释放）；面板销毁兜底
- FGUI 层级快照与实际 UI 不同步时以 bytes/实机为准，让用户重跑 Unity 菜单 FGUI/Export All Package Hierarchies（09-03 已踩过，本次又遇到——grep 快照见 Graph，实际已转 Component）

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s1、s9/panel/activity/act1105/Act1105Game.lua |
| 特效工具 | base/module/uifunclib.lua:1939(addEffectGo)/2093(addEffectGoMulti)/1913(tryPlayEffectSound) |
| 节点封装 | base/module/node/fguiNode/base.lua:70-82(addChild→addNativeChild assert)、GComponent.lua:53、goNode/prefab.lua:54(createPrefab nil 无父) |
| GoWrapper 源码 | Assets/FairyGUI/Scripts/Core/GoWrapper.cs:44/97/233-259/279-290/347-369、DisplayObject.cs:1785(SetParent) |
| 特效表 | autocode/Effect.lua:2012-2023(12419/12421 无 Sound) |
| FGUI 层级 | .claude/fgui_hierarchy/Act1105.md:244(ComBtnEffect 定义)/2566-2569(两实例) |
| 参考先例 | s2~s9/panel/godBeast/{GodBeastUp,GodBeastCamp,DonateExp}.lua(addEffectGoMulti 用法) |

## 已知问题（已核实事实）
- guardTimer 3s 超时无论原因都弹 38899（次数不足文案），网络异常场景文案错位——历史已知未处理
- HOLD 长按特效超 1.5s 自灭（LastSec 定时器），按住期间特效不常驻——现状行为，改否属项目决策
