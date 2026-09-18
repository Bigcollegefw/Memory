---
project: act1105_fishing
date: 2026-09-03
seasons: 仅 s9
description: 玩法交互四连修：暂停功能(计时dt化+标志位门)、次数消耗时机后移到抛竿、btnTips 提示按钮可操作、spine 同名短路顿挫根治
related_projects:
  - project_act1105_fishing
  - project_fgui_package
---

# 钓鱼 Act1105 (s9) - 暂停/消耗时机/tips交互/spine顿挫 四项修复

## 本次任务
btnPause 弹暂停菜单但溜鱼 30s 照跑(主 bug)→ 引出计时架构重构；次数消耗从"进渔场"后移到"抛竿"；btnTips 加可点交互；点按连击顿挫定位到 spine 封装同名短路并根治。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 重构 | s9/panel/activity/act1105/Act1105Game.lua | ①计时全面 dt 化+暂停门 ②btnPaoGan 发 s_start_fish(消耗后移) ③initTipButton/onTipTap ④playSpine 单次动画分流 replaySpineOnce |
| 修改 | s9/panel/activity/act1105/Act1105Menu.lua | btnCont/close 恢复游戏(resumeGamePanel)；btnExit 仅 state>0 发 settle(0)(state0 未扣次数无局直接退) |
| 修改 | s9/panel/activity/act1105/Act1105Settle.lua | btnRegame 改本地重开 PANEL.create(不再发 s_start_fish)；结算鱼图改 showpanel/ 路径 |
| 修改 | s9/panel/activity/act1105/Act1105Fishery.lua | btnChoose 改本地开 GAME(不发协议)；c_start_fish 监听改刷 playCnt(前向兼容) |
| 修改 | s9/panel/activity/act1105/Act1105DataMgr.lua | 加 c_start_fish 监听刷 _playCnt(playCnt 字段 nil 时忽略) |

## 关键决策

### 1. 暂停 = 计时 dt 化 + 标志位门(照 Act1070 模式)
- **选了**: 把 30s 倒计时/每秒衰减/咬钩/提杆窗/收杆 5 类 timer 全部改为 updateFrame 每帧 dt 累计(`_fishLeft/_biteLeft/_liftLeft/_shouganLeft` 字段递减)，`updateFrame` 开头一行 `if self._paused then return end` 冻结全部
- **原因**: 项目 timerHandler 只有 create/remove **无 pause API**；`createCountDownTimer` 底层 createTimerByWidget 是**服务器时间戳差值驱动**(base.lua:482)，标志位挡不住时间流逝，必须 remove+重建；而 dt 驱动天然支持一处标志位冻结，永不漏。Act1070(前身)就是这个模式(LIB.update 单入口 + _playing 门 + resume 重置 _lastUpTs 时间基准)
- **没选**: remove+按 state 分发重建 timer(边界多: 剩余时间取整/漏重建/防双结算，且每加新 timer 都要记得同步 resume——弹窗与计时器两套系统手工协调正是 bug 根源)
- 细节: 衰减改 `decayRate * dt` 连续扣(与原每秒整扣数学等效)；倒计时整秒变化才 setText；decay/loop 都在暂停门内；spine 冻结用 `ClearState()`(照 Act1070 clearAni)，恢复 playStateAni 按状态重播基础循环(不逐帧续播)

### 2. 次数消耗时机后移: 进渔场免费，抛竿才消耗
- **链路**: btnChoose→本地开 GAME(state0) → btnPaoGan: playCnt≤0 弹 38899 拦截 → `_casting=true` 防连点 → `s_start_fish(fisheryId)`(服务端此刻校验+扣) → guardTimer 3s 兜底 → `c_start_fish(isRare[,playCnt])` 回包 → GAME: 清 casting/设 rarity/startBite(true) 真正抛竿；DataMgr/Fishery: playCnt 直刷
- **关键事实**: 客户端 `_playCnt` 唯一写入点是 c_req_fish_info/c_start_fish 回包(只读缓存，客户端从不扣)；isRare 改回包驱动后 btnRegame 重开不用传参
- **防卡死**: btnRegame 先 `PANEL.closeImmediate("ACT_1105_GAME")` 再请求(曾因回包不来卡死 state4 残骸)

### 3. btnTips(n1/n2) 转发式交互
- **结构**: btnTips 组件内 TextField n0 + Button n1(gear=Disp:tipBtn[左按钮]) + Button n2(gear=Disp:tipBtn[右按钮])，左右各一个大渔轮按钮
- **实现**: initTipButton 给 n1/n2 统一绑 TouchBegin/End: 长按型→`_holdBtn=dir.btn`+自记 `_tipHold`(TouchEnd 按**记录**清，不能按当前 dir——力竭换向后 dir 已变)；点按型 getBtnConf widgetPath={"btnTips","n1"} → onTipTap → onReelTap(dir.btn)(内部 guard 全复用)
- **与实体按钮唯一差异**: btnTips 路径不清 showTips(提示保留到力竭/换向)；实体按钮 TouchBegin 清
- **注意**: FGUI 资源更新后须重跑 Unity 菜单 FGUI/Export All Package Hierarchies 更新 .claude/fgui_hierarchy/，否则查的是旧快照(本次 n2 就是这样误判过"右侧无按钮")

### 4. spine 顿挫根治: 单次动画直调 state:SetAnimation
- **根因**(读项目 spine-unity 源码实锤, SkeletonAnimation.cs:112-128): `AnimationName` 属性 setter 有**同名短路**——`_animationName == value && entry.Loop == loop` 直接 return 什么都不做。点按动画 getDirAni("dian") 随机 `_shang/_xia` 变体，连点随机到同名被吞(50%概率)→动画停在当前位置不重播→顿挫；异名正常硬切(切换动画永远正常的原因)
- **隐藏细节**: `_animationName` 缓存只在 setter 更新，fallTimer 切回 yujing 时也更新→间隔>0.5s 的同名点击正常，只有"快速+连点+随机同名"三合一才触发
- **修法**: playSpine 分流——单次动画(isLoop==false)走 replaySpineOnce 直调 `self._spineNode._animation.state:SetAnimation(0, name, false)`(spine 程序化 API，源码注释明说不受属性短路影响)；循环动画继续走属性法(同名短路对循环恰是防每帧重设的保护)。pcall 包裹，失败 fallback "先赋空再赋值"破坏缓存比对(同帧两步无闪烁)
- **教训**: "去掉随机变体"不能单用——固定名后 100% 同名 100% 被吞更卡

## 可复用模式

### 暂停门模式(动作/QTE 型小游戏)
```
_createLoop: createFreTimer(每帧, dt钳制0.1) → updateFrame(dt)
updateFrame: if self._paused then return end + 按 _state 分发 updateXxx
各阶段计时 = 字段赋初值 + updateXxxTimer 里 dt 递减 → 到 0 调状态跳转
pauseGame: 置 _paused + 清 hold 态 + spine ClearState + 取消未决 fallTimer
resumeGame: 清 _paused + 按状态重播基础循环动画
穿透防御: 所有 touch 入口(onTouchUp/TouchBegin/状态跳转函数)加 _paused 挡——弹窗不遮底层按钮
```

### spine 封装能力边界(base/module/node/goNode/spine.lua)
- `_animation` = Spine.Unity.SkeletonAnimation(C#对象 Lua 直持有，**直访内部成员是项目既成事实**，Act1070 clearAni 先例)
- 封装 setAnimation 走 `AnimationName` 属性(trackIdx 形参**没透传**，固定 track0)——有同名短路，单次重播必须直调 `._animation.state:SetAnimation(0,name,false)`
- 无 AddAnimation/时长查询/完成回调；SPINE_DUR 常量表是**假定值**(dian=0.5 与资源实际可能不符，fallTimer 定格间隙来源之一)
- SLua 遍历 C# 集合: pairs 只吃 table；ExposedList 用 `.Count + .Items[i]`(下标 0 起)；spine-unity 4.x 命名大写(Name/AnimationName)

### 转发式提示按钮交互
提示组件内按钮直接转发到实体按钮逻辑(读 `_fish.dir` 分流长按/点按)，guard 全复用；TouchEnd 按按下时的**自记目标**清，不按实时状态清

## 注意事项
- **PANEL.create 已存在面板 = closeImmediate 销毁 + 全新 genPanel**(base.lua:796-799)，重开面板状态必然干净(InitFunc→restart)；但回包不来时旧面板残留→"先关再请求"模式(btnRegame/btnChoose 同款)
- **timerHandler 的 createOnceTimer/freTimer 不受暂停门影响**(真实时间驱动)——暂停时必须手动 remove 的是 fallTimer/guardTimer 这类"未决单次回调"
- **诊断打印里 os.clock() 墙钟 vs 逻辑 dt 的差 = 预警期(1s) + 暂停时长**，不是计时 bug
- MENU 是 WINDOW+notMaskTouch 不遮底层按钮，所有 GAME 按钮入口都要 _paused 挡(本次已全加)
- **c_start_fish 客户端 pto 定义(netpconf s9)只有 rarity 字段**，服务端回包加 playCnt 后须协议表同步重新导出，否则直刷链路( Fishery 标题/DataMgr 缓存)收不到该参数；未导出前靠每局 Settle.reqData 兜底，链路自洽
- guardTimer 3s 超时弹 38899 是文案错位(网络超时≠次数不足，未处理，现保留)；超时解锁后重试若首次实为回包丢失存在双扣可能，需服务端按局幂等(联调项)

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s9/panel/activity/act1105/{Act1105Game,Act1105Menu,Act1105Settle,Act1105Fishery,Act1105DataMgr}.lua |
| 参考前身 | s9/panel/activity/act1070/{Act1070Game,Act1070Lib,Act1070GameMenu}.lua |
| timer 基类 | base/module/fairyGUI/panel/base.lua(createTimerByWidget 服务器时钟)、base/module/timerHandler.lua |
| spine 封装 | base/module/node/goNode/spine.lua、base/module/uifunclib.lua:1823(addSpineNode) |
| spine 源码 | Assets/csharp/external/Spine/Runtime/spine-unity/Components/SkeletonAnimation.cs:103-129(AnimationName 同名短路) |
| FGUI 层级 | .claude/fgui_hierarchy/Act1105.md(btnTips n1/n2、Game 组件) |

## 已知问题(已核实事实)
- guardTimer 超时无论原因都弹 38899(次数不足文案)，网络异常场景文案错位——行为现状，处理与否属项目决策
- btnRegame 本地重开 PANEL.create 未传 fisheryIndex，InitFunc(fisheryIndex) 收 nil 时 setControllerIndex("bgFishery", nil) 的表现未实测(用户自行改动，以实机为准)
