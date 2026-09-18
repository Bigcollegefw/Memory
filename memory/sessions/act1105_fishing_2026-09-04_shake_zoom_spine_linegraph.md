---
project: act1105_fishing
date: 2026-09-04
seasons: "s9 为主（Act1105Game.lua）；uifunclib 笔误修复与 FGUI 结论全赛季公共"
description: 溜鱼表现层落地：spine 挂 lineGraph、震屏+镜头拉近方案A、GoWrapper 坐标链排障、力竭/结算两处状态泄漏修复、QTE 完美窗口口径定稿
related_projects:
  - project_act1105_fishing
  - project_fgui_package
---

# 钓鱼 Act1105 溜鱼表现层 - 震屏/拉近/spine载体/状态泄漏修复 (s9)

## 本次任务

需求 D134-136（长按拉近镜头持续震屏、点按震屏1次、幅度走 Const 14~17）落地：spine 载体从自建 graph 迁到 FGUI 预置 lineGraph，震屏+缩放控制 ComScene 组实现；修复 spine 不显示、力竭仍震、失败结算 spine 残留动画三处问题；定稿 QTE 完美窗口口径。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `Assets/StreamingAssets/script/s9/panel/activity/act1105/Act1105Game.lua` | 见下表逐项 |
| 改 | `Assets/StreamingAssets/script/base/module/uifunclib.lua:1870` | `if xoffset ~= 0 or xoffset ~= 0` 笔误 → 第二个改 `yoffset`（只传 y 偏移的调用此前被静默跳过） |
| 改 | `Assets/Editor/FGUIHierarchyExporter.cs` | DescribeProps 补 `grp=组名` 输出（GObject.group 属性一直有，导出器原先没导）——组成员关系机器可查 |

### Act1105Game.lua 逐项

| 位置 | 改动 |
|------|------|
| CONST_KEY | 补 ZOOM_SCALE=14 / TAP_SHAKE_RATE=16 / TAP_SHAKE_DUR=17；SHAKE_AMP=15 改名 HOLD_SHAKE_RATE（语义改倍率） |
| 文件头常量 | SPINE_POS={0,-280}（lineGraph 参考系）；SCENE_FX_MEMBERS={n21,n71,n70,n67,lineGraph}；SCENE_CENTER={640,360}；SHAKE_BASE_AMP=6（基准像素，Const 倍率乘其上） |
| initSceneFx（新） | `_comScene` 赋值（救活死代码）+ 五成员按 `(640-x)/w, (360-y)/h` 统一 setPivot(true) + setXY(640,360) |
| initSpine | 载体改 `getWidgetChild("lineGraph")`，删 createGraph/addChild/SetChildIndex 段 |
| restart | 清 `_shake` 前先按旧 base 复位组 xy + 成员 setScale(1,1)，防震动残位固化成新 base |
| updateShake | ① impulse 衰减 dt*3 → dt/Const[17]；② 震幅=SHAKE_BASE_AMP×Const 倍率(15/16)；③ 补 `not _fish.exhausted` 守卫；④ 新增 zoom 段 `1+(Const[14]-1)*cont` 驱动成员 setScale |
| gameOver 失败分支 | 补 `playSpine("idle2", true)`（此前失败不碰 spine，长按循环动画在透明结算窗下无限重播） |

## 关键决策

### 震屏/缩放不控 FGUI 相机，走方案A（组位移 + 成员中心pivot缩放）
- **选了**: 震动走 `comScene:setXY`（GGroup.SetXY→MoveChildren 级联成员）；缩放走每个成员各自 `setScale`，成员 pivot 预先归一到画面中心
- **原因**: ① StageCamera 全项目 UI 共用，动相机=全 UI 抖+hitTest 错位；② GGroup 无 scale 级联（见可复用模式）；③ 成员 pivot 归一后 setScale 不动 xy，与组级震动的增量平移**天然正交**，两套逻辑不打架
- **没选**: 控相机（影响全 UI 栈+点击热区漂移）；ComScene 升级 Component（gear 不能跨组件引用，bgFishery 控制器要搬家+改 Lua 调用处）；震动缩放全下放成员级（base/锚点数学全在 Lua，代码量大）
- **成员名单**: 背景三张(n21/n71/n70)+n67+lineGraph。n67 在组里靠组 bounds 数学证实：组高 961 = n67 底边 841 撑出（背景底边只有 840）

### spine 落点公式（GoWrapper 坐标链）
```
spine 屏幕落点 = 载体GObject(xy) + (xoffset, −yoffset)     ← y 在 DisplayObject.SetPosition 处翻转 (v.y=-yv)
```
- lineGraph 被设到 (640,360) → SPINE_POS={0,-280} → 落点 (640,640)。旧自建 graph 方案 (0,1000)+(640,360) 落点相同——**总和不变，参考系变了**
- 排障教训：换载体后偏移值必须按新参考系重算，且 GoWrapper 的 pivot 补偿失效（见下）

### QTE 完美窗口口径定稿（2026-09-04 用户定稿）
- 需求 D92-93 原文是完美窗中心 **随机**（[0.5,4.5]s 内 rand）；实现是**固定锚在"环缩到与按钮边框重合"时刻**（≈2.03s，由 `_perfectScale=按钮宽/环宽≈0.713` 反推 `perfectCenter=window×(1−perfectScale/RING_START)`）
- **定稿：固定锚定更好**（视觉对齐即时机，操作反馈强于随机防背板），不改
- Const[4]=提杆总窗5s（环收缩动画分母+超时判负）；Const[3]=完美窗±0.5s 容差；完美奖励=Const[19] 溜鱼+5s

## 可复用模式

### FairyGUI GGroup 三特性（源码级，FairyGUI/Scripts/UI/GGroup.cs）
1. **不是容器**：继承 GObject 非 GComponent，无 AddChild；成员物理上仍是父容器的 child，靠 `child.group == this` 关联。**spine/动态节点不能挂进组**
2. **setXY 级联**：GObject.SetXY 里 `if (this is GGroup) MoveChildren(dx,dy)`（GObject.cs:451）——增量移动所有成员，组级震动可行
3. **setScale 无级联**：HandleScaleChanged 只作用自身 displayObject，GGroup 构造不创建 displayObject → 对组 setScale **静默无效**（不报错）
- 运行时枚举组成员：Lua 无直接 API，靠名单硬编码；编辑器侧可用导出器的 `grp=` 标记查

### spine 挂 FGUI 的渲染与坐标链（全项目通用）
- `addSpineNode(graph, id)` assert 要求载体 **GGraph**；内部 `setScriptObj` → `SetNativeObject(spineRootGo)` → **spine GO 直接替换 graph 的 displayObject**（GoWrapper 包装），不是子物体挂载
- GoWrapper（FairyGUI/Scripts/Core/GoWrapper.cs）：spine GO `SetParent(wrapper, false)` 保持 localPosition；**`SetSize(0,0)` 使 contentRect=0×0 → pivot 补偿恒为 (0,0)，对它 setPivot 无效**，setXY 是裸挪
- 意外补偿：GoWrapper 的缩放锚点=其 gameObject 位置——若把载体 setXY 到画面中心，setScale 缩放恰好围绕中心，zoom 语义自动正确
- 层级：spine 渲染顺序=载体 graph 在编辑器中的显示顺序（GoWrapper 靠 renderQueue 3000 + FGUI 排序）；自建 graph 方案靠 SetChildIndex 手动调层级

### 中心 pivot 统一公式（多节点整体缩放）
```lua
m:setPivot((CENTER.x - x) / w, (CENTER.y - y) / h, true); m:setXY(CENTER.x, CENTER.y)
```
全屏矩形算出恰 (0.5,0.5)；非全屏成员得超界负值——FairyGUI SetPivot 无 clamp、DisplayObject 纯线性数学，**超界安全**。代价：美术改节点位置不用改代码（pivot 动态算）

### 轮询型守卫 vs 入口型守卫
每帧轮询函数（updateShake/updateHoldFeedback 这类）的状态条件清单是手工维护的，新增状态（如 exhausted）时容易漏一处；入口型（onReelTap/onUpdateHoldScore）守卫集中在函数头不易漏。**加新状态时优先排查所有轮询型判定**

## 注意事项

- `addSpineNode` 的 extData.xoffset/yoffset 在 uifunclib:1870 修复后可用；它是**增量式**（当前值+offset），spine 初建 localPos=(0,0) 时等价绝对。lineGraph 参考系下 SPINE_POS={0,-280}
- Const[15]/[16] 语义是**倍率**（0.2/0.35），必须乘基准像素（SHAKE_BASE_AMP=6），单当像素用不可见
- 力竭休整期（Const[21]=2s）`f.dir/warnT/_holdBtn` 全保留不清——所有依赖这三者的判定都要显式查 `f.exhausted`
- spine 循环动画不依赖 updateFrame（SkeletonAnimation 自驱），结算/切场景时不切动画就会一直播
- 结算窗 ACT_1105_SETTLE 是 WINDOW+notMaskTouch+透明背景，底层 Game 面板继续渲染——spine 状态残留会被玩家看到

## 关联文件

| 角色 | 路径 |
|------|------|
| 主改动 | `Assets/StreamingAssets/script/s9/panel/activity/act1105/Act1105Game.lua` |
| spine 挂载公共函数 | `Assets/StreamingAssets/script/base/module/uifunclib.lua` (addSpineNode:1823) |
| spine 节点包装 | `Assets/StreamingAssets/script/base/module/node/goNode/spine.lua` (clsFguiSpine, setLocalScale 抹平 spine 默认 0.01 缩放) |
| FGroup 源码依据 | `Assets/FairyGUI/Scripts/UI/GGroup.cs` / `GObject.cs:449-452` |
| GoWrapper 源码依据 | `Assets/FairyGUI/Scripts/Core/GoWrapper.cs:95-114` |
| FGUI 层级参考 | `.claude/fgui_hierarchy/Act1105.md` (Game 组件, ComScene 组 2346 行附近) |
| 层级导出器 | `Assets/Editor/FGUIHierarchyExporter.cs` (grp= 输出) |
