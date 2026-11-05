---
project: act1105_fishing
date: 2026-09-22
seasons: "s9 主开发；s1/s3/s6/s7/s1001 有同名面板（用户手工同步，s1 已同步至最新）"
description: 华为X5 比方屏适配：视频背景三层黑边模型、bgLoader 外包基类 tryAdjustImgBgSize、lineGraph 钉中心保策划调参、两类"resize 后失效"bug 根治（pivot 再入 / shake 基准 stale）、s1 鱼竿消失定位为 autocode Spine 表漏 50014
related_projects:
  - project_act1105_fishing
  - project_fgui_package
---

# 钓鱼 Act1105 屏幕适配终版 + 视频背景黑边 + s1 鱼竿消失 (s9 主)

## 本次任务

华为X5（qcf11 模拟 624×556，比例 1.12 < 4:3）下钓鱼页上下黑边 + 鱼竿偏高 → 查清全链路 → 适配体系三轮重构到终版；期间修掉两个"改窗口后失效"的 bug；最后排查 s1 鱼竿消失（autocode 表问题，非代码）。

## 核心知识：屏幕适配全链路（源码级）

**分辨率策略**（fguiHelper.lua setDesignResolution）：长宽比 <16:9 → 设计 1280×960；横屏且 <4:3 再走 MatchWidth（含刘海扣除）→ **GRoot 变成 1280×(960×屏比/1.333)**，华为X5 = 1280×1141。比 4:3 更方的屏幕"取临近分辨率有黑边"是项目既定行为。MatchWidth=锁 x 铺满、y 随比例伸缩；MatchHeight 反之（16:9+ 走这条，左右多显内容无黑边）。

**面板跟随**：fullScreenPanel onInit 里 `addRelation(GRoot, Size)` + `makeFullScreen()` → 面板=GRoot 实际尺寸；onInit 在 PANEL 基类 `__init__` 第 64 行就调（New 内部、addChild/InitFunc 之前）——InitFunc 里读到的成员坐标已被组关联动过。

**视频背景三层链**（黑边必须分层看）：
```
bgLoader(FGUI框, 编辑器1600×960) → RT(创建时拷贝框尺寸) ← VideoPlayer 按mp4原生比例画进RT
```
- FGUI 层黑边 = 框没盖住面板（cover 可消）
- RT 内部黑边 = mp4 比例≠框比例，播放器 fit 留黑（只有"框比例=片源比例"能消，cover 治不了）
- 实测：Login mp4 1280×720(1.778) 画进 RT 1620×960(1.688) → 内部上下各~24px×cover1.189≈2.5%/边，这就是 Login 残留细黑边；钓鱼页曾 = 内容带90px + 内部30px

**Login 为什么稳**：loaderBg 命中基类 `getImgBgList()={"imgBg","loaderBg"}` 名单 → onInit+每次屏幕变化自动跑 `FUNCLIB.tryAdjustImgBgSize`：`setPivot(0.5,0.5)+setScale(max(宽比,高比))+center()` 三步全**无状态绝对值**，不看历史 → 怎么改窗口结果都确定。

## 终版架构（2026-09-22，取代 09-04 节的快照锚点做法）

| 成员 | 位置 | pivot | 缩放 |
|---|---|---|---|
| bgLoader | 基类 tryAdjustImgBgSize（覆写 `getImgBgList` 返回 {"bgLoader"}） | 基类固定 0.5/0.5 | updateShake 每帧 `cover基准×zoom` |
| lineGraph | **代码每次钉面板中心**（`SCENE_FX_PIN_CENTER`） | init 一次性锁定 | updateShake `zoom` |
| n67 | ComScene 组居中关联，代码不碰 | init 一次性锁定 | updateShake `zoom` |

- **lineGraph 必须钉中心的原因**：applySpinePos 鱼竿落点公式 = `lineGraph.xy + (目标位−面板中心)`，前提是 xy==面板中心；组关联有 ~3px bounds 不对称 + 组bounds随成员变动 → 策划调 spineX/spineY 的参照系会漂
- **一次性 pivot 锁**：init 时把「当前位于面板中心的局部点」设为 pivotAsAnchor 锚点（`setPivot((pw/2-x)/w,(ph/2-y)/h,true)` + 配对 `setXY(pw/2,ph/2)` 消语义切换跳变）。n67 分数为超界负值，FairyGUI 无 clamp 安全
- pivot 公式的坐标系前提：getXY 是**父容器局部坐标**（GObject.xy 定义），公式三量同在面板局部系，面板自身被挪（如刘海 setXY）不影响
- refreshSceneFxAnchors 只管缩放+lineGraph钉位；restart 复位到 base；震动仍走组 setXY（MoveChildren 级联）

## 两个"resize 后失效"bug（同一类病：帧循环常驻写入者 + 一次性捕获的基准）

1. **pivot 增量公式漏加当前 pivot**：`pivot=(中心-xy)/wh` 假设 xy=左上角，只在首次成立；pivotAsAnchor 下 xy 指锚点 → 二次进入把节点甩飞 ~pivot×尺寸（实测 bgLoader 位移 ~950px，Transform 图1图2 对比定位）。教训：我当时注释写"天然幂等"是数学错误
2. **_shake.baseX 只捕获一次**：updateShake 每帧 `comScene:setXY(base+ox)`，resize 后组关联摆好的新位置每帧被拽回旧基准 → 打印显示 tryAdjustImgBgSize 正确执行（sc=1.189）但下一帧被毁，底部 210px 黑边、重进面板才好。修：onAdaptScreenSize 里 `base=当前组位−lastOx/lastOy`（updateShake 每帧记 lastOx/lastOy）
- **检查清单**：写每帧写位置/缩放的逻辑，必问"基准在面板尺寸变化后还有效吗？屏幕变化钩子里重置了吗？"

## s1 鱼竿消失（2026-09-22 定案，配置问题非代码）

- 症状：s1 进 Game 鱼竿 lineGraph 消失，其他正常；静态对比 s1/s9（Conf.lua 同包同组件、InitFunc/函数定义/常量）全一致
- 探针：initSpine 失败分支加 `print err`（原代码 pcall 静默吞错）→ `autocode/Spine.lua:225: attempt to index field '?'`
- 根因：**autocode/Spine.lua 的 spine 表只到 50013，没有 [50014]**；资源 `assets/res/spine/e50014.b` 在盘上。getPath(50014) 取 nil.Path 报错被吞 → 所有赛季鱼竿无声消失（s9 同挂，只是先在 s1 发现）。此前 s9 能用说明表里曾有过——某次重导表弄丢
- 修复属配置侧：把 e50014（Path=`assets/res/spine/e50014/e50014_skeletondata.asset`）登记回 spine 配置表重新导表；手工补 autocode 行可临时验证但会被重导覆盖
- 教训：**pcall 吞错必须打 err**——表配置问题被包装成"玄学消失"

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改(重构三轮) | `s9/panel/activity/act1105/Act1105Game.lua` | 终版架构如上；onAdaptScreenSize 重置 shake 基准；updateShake 记 lastOx/lastOy |
| 改(用户手工同步) | `s1/panel/activity/act1105/Act1105Game.lua` | 同步终版；initSpine 失败分支有调试 print |
| 改(调试) | `base/module/funclib.lua:~830` | tryAdjustImgBgSize 加 print（TODO 临时调试，**仍在**） |
| 改(调试) | `base/module/node/goNode/videoPlayer.lua:~58` | [videoRT] 打印（TODO 临时调试，**仍在**） |

## 关键决策

### bgLoader 蹭基类名单 vs 自己算 cover
- **选了**: 蹭名单（3 行覆写 getImgBgList），Login 同款零维护
- **原因**: 机制全项目验证过；缩放冲突无害（基类 resize 写一次、updateShake 每帧写同值幂等，后者是最终写入者）；委托拆开做（位置/pivot 给基类，缩放留自己）
- **没选**: 自己算 cover 不写位置（多 ~5 行，位置依赖组关联配置）；早期曾因"setScale 冲突"整体否决过蹭名单——错在没意识到冲突 benign 且可部分委托

### n67/lineGraph 位置归还关联层，但 lineGraph 例外
- **选了**: n67 全归还（±3px 无感）；lineGraph 保留代码钉中心
- **原因**: 用户提出"位置交给适配层、代码只管缩放震动"方向正确——每帧写位置是过度控制，催生了整条 bug 链；lineGraph 因策划调参参照系必须精确而例外
- **没选**: 全员代码钉中心（旧做法，多余写入者）；全员归还（鱼竿参照系会漂）

### 无状态绝对值 vs 增量叠加
- Login 三行成立靠三个隐藏前提（节点中心=轴心/单节点/该居中）；Act1105 三条全不满足（多节点共享缩放轴+n67 不搬家+updateShake 每帧写 scale）→ 必须一次性锚点锁+cover 组合。复杂度是"不上组件化"（gear 不能跨组件引用）的代价；若场景做成 Component 会坍缩回 Login 形态

## 注意事项

- 调试打印三处待删（funclib / videoPlayer / s1 initSpine），等 Spine 表修复+鱼竿回归验证后清理
- s1 与 s9 是**手工同步**、已有分叉（s1 有 FEEDBACK_EFF_ID 等），同步时要逐段核对
- qcf11 有"华为X5"分辨率模拟（Screen.SetResolution 624×556），是复现比方屏问题的标准入口
- 组关联与基类 center() 共存不冲突：触发条件正交（关联只响应面板 resize，center 只在 init/resize 跑，震屏挪组谁都不管）；cover 走 setScale 不改 GObject 尺寸，组 bounds 不重算

## 关联文件

| 角色 | 路径 |
|------|------|
| 主文件 | `Assets/StreamingAssets/script/s9/panel/activity/act1105/Act1105Game.lua` |
| 背景适配公共函数 | `Assets/StreamingAssets/script/base/module/funclib.lua` (tryAdjustImgBgSize:816) |
| 面板基类(名单/onInit/makeFullScreen) | `Assets/StreamingAssets/script/base/module/fairyGUI/panel/fullScreenPanel.lua` |
| 分辨率策略 | `Assets/StreamingAssets/script/base/module/fairyGUI/fguiHelper.lua` (setDesignResolution:233) |
| 视频节点(RT 创建) | `Assets/StreamingAssets/script/base/module/node/goNode/videoPlayer.lua` (setTargetTextureByLoader:42) |
| spine 表(漏50014) | `Assets/StreamingAssets/script/autocode/Spine.lua` (getPath:225) |
| 面板生命周期 | `Assets/StreamingAssets/script/base/module/fairyGUI/panel/base.lua` (PANEL.create:766 / __init__内onInit:64 / InitFunc:776) |
