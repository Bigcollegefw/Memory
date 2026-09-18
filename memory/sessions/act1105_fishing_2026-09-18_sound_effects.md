---
project: act1105_fishing
date: 2026-09-18
seasons: 仅 s1（其他赛季 act1105 拷贝未同步音效）
description: 按 autocode/Sound.lua 的 Comment 规格接入钓鱼 19 条音效，含三轮口径修正（摁对判定对齐得分/每方向首按发力/三渔场分环境音/力竭才播长按结束/长按按下不播摁对音）
related_projects:
  - project_sound_wwise
  - project_act1105_fishing
---

# 钓鱼 Act1105 音效接入 (仅 s1) - Sound 表 Comment 驱动全量接线

## 本次任务
策划在 `autocode/Sound.lua` 新增 10547~10565 钓鱼音效条目，每条 Comment 写明触发时机；按 Comment 语义接入 s1 钓鱼面板，不明确处向用户确认了 4 个口径后实施，随后按用户反馈修正 3 轮。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | s1/panel/activity/act1105/Act1105.lua | InitFunc 播 10547 打开主面板 |
| 修改 | s1/panel/activity/act1105/Act1105Game.lua | 主体：SOUND_ID 表 + 4 个辅助函数 + 15 处挂点 |
| 修改 | s1/panel/activity/act1105/Act1105Settle.lua | InitFunc 按 bWin 播 10564/10565 胜负结算 |

## 音效挂点总表（对照代码现状核实过）
| ID | 时机 | 挂点 |
|---|---|---|
| 10547 | 打开主面板 | Act1105.lua:10 InitFunc |
| 10566/10567/10568 | 三渔场环境循环(赤壁/汉水/锦江) | Game InitFunc 按 fisheryPanel._curFisheryId 查 `SOUND_ID.AMB_FISHERY{[1001]=10567,[1002]=10566,[1003]=10568}` 起播；ReleaseFunc 停 |
| 10549 | 抛竿按钮点击(校验通过后) | onPaoGanTap，在 for_caller.s_start_fish 前 |
| 10550 | 抛竿动画 | startBite（跟 playSpine("paogan") 同点，即 c_start_fish 回包后，弱网超时不播） |
| 10551 | QTE 出现 | startQteRing（_qte 创建后） |
| 10552/10553 | QTE 判定普通/完美 | onLaGanTap：记 `bQte=state==2`，judgeQte 后按 `_perfectQte` 分流 |
| 10555 | 溜鱼方向提示出现 | updateFishDirState warnT 到点且未按住正确钮 → showTips 处 |
| 10556 | 摁错/无效按压 | playReelPressSound else 分支（见下方矩阵） |
| 10557 | 点按方向摁对且可得分 | playReelPressSound（见下方矩阵） |
| 10558 | 鱼竿弯折循环 | onBite 起播存 `_bendAudio`；gameOver(两分支)/pauseGame 停；resumeGame 在 state 2/3 续播；restart 兜底停 |
| 10559 | 发力=每方向段首次有效点按 | onReelTap 得分路径 `if not f.faliPlayed`；pickFishDir 重置 `faliPlayed=nil`（新方向重计） |
| 10560 | 鱼挣扎 | onBite + updateFishDirState 力竭分支（两处 playSpine(_shanggou) 后） |
| 10561 | 长按循环 | updateHoldFeedback 起按边沿存 `_holdAudio` |
| 10562 | 长按结束：力竭打断才播 | updateHoldFeedback 停止边沿 `else` 分支（主动松手只停循环无声） |
| 10563 | 收杆动画 | gameOver(true) playSpine(_shougan) 后 |
| 10564/10565 | 胜/负结算 | Act1105Settle.lua:5 InitFunc |
| 10554 | 策划标注"忽略不用接" | 未接 |

## 关键决策
### 按压音 10556/10557 的判定矩阵（三轮修正的最终态）
- 挂在**触摸按下**（initReelButtons setTouchBeginFunc）和 **PC 键盘 GetKeyDown**（updateKeyboard），不在 onReelTap——onReelTap 对按错是 early return 挂不上
- 矩阵：长按方向按下长按钮本身→**无声**(10561 循环承担)；长按方向按错侧/点按方向按错→10556；点按方向按对+可得分→10557；非得分态(力竭/提示未出/分满)按压→10556
- "可得分"与 onReelTap/updateHoldScore 同口径：`not exhausted && warnT>=_warnDur && dirScore<cap`——修掉了"力竭期间按旧方向钮仍播 10557"（力竭时 f.dir 保留旧方向到 pickFishDir 才换，是坑源）
- 用户定口径：10557 只属于点按方向；10556 是兜底按压反馈

### 10548 弃用 → 三渔场分环境音
- 原单条 10548 进 Game 播循环；用户后改为 10566/10567/10568 按 `_curFisheryId` 三选一（1001汉水→10567/1002赤壁→10566/1003锦江→10568）
- 生命周期不变：进 Game 播、退 Game 停（ReleaseFunc 兜底）
- 查不到 fisheryId 就不播（宁无声不播错）

### 循环音效句柄管理
- 句柄存 `self._ambAudio/_bendAudio/_holdAudio`，`stopFishAudio(key)` 统一释放（releaseAudio 内部带 isValid 检查，mute 时句柄为 nil 天然安全）
- Game 新增 ReleaseFunc 只停音效不碰视频——视频"刻意不写 ReleaseFunc"是防 pause 循环回绕黑帧，音效 release 无此问题；所有退出路径（Settle backToFishery 的 closeImmediate / Menu btnExit / onActEnd）都汇到 ReleaseFunc
- 暂停口径：弯折/长按循环暂停即停，恢复时 state 2/3 弯折续播；环境音暂停期间持续播；restart（重钓）不停环境音、兜底停弯折/长按

### 10562 只在力竭打断时播
- updateHoldFeedback 停止边沿按 `f.exhausted` 分流：力竭（按到头，手还按着被系统打断）→播；主动提前松手→只停循环无声
- 力竭两成因（方向窗口时间到 / 分满60）都播——都属"系统打断"，策划若要区分需在 updateFishDirState 力竭分支加成因标记

## 可复用模式
音效接入三件套（面板内）：
```lua
function clsPanel:playFishSound(soundId)
    return WWISE_MANAGER.getInstance():playEffectById(soundId)  -- 返回句柄，一次性可不存
end
function clsPanel:stopFishAudio(key)      -- key = "_xxxAudio" 字段名
    local audio = self[key]
    if audio then
        self[key] = nil
        WWISE_MANAGER.getInstance():releaseAudio(audio)
    end
end
```
- 一次性音效：`self:playFishSound(ID)` 直接调
- 循环音效：句柄存字段 + 生命周期终点（状态切换/暂停/ReleaseFunc）逐处 stop
- 按压类音效挂 setTouchBeginFunc/键盘 GetKeyDown，判定条件与对应得分/生效函数的 guard 完全同口径，避免"有声无效果"

## 注意事项
- **接入规格就是 autocode/Sound.lua 里每条的 Comment 字段**——新活动接音效先读表里 Comment；10554 这类"忽略不用接"也是策划写在 Comment 里的
- 10564/10565 的 EventName 在表里带尾部换行（`Play_diaoyu_jiesuan_putong\n\n`，策划填表带回车）——实测不响找策划清表格，代码侧不用改
- btnTips n1/n2 转发交互不播按压音（与点按特效 `fromTip` 跳过同口径）
- Sound 表条目只有 Comment+EventName 没有 ResName/IsLoop 是正常的：Wwise 走事件名驱动，循环性由 Wwise 事件自身决定，客户端只管起停；legacy SOUND_MANAGER 路径才依赖 ResName（fn=nil 直接 return）
- 用户偏好简短注释：会话中加的长解释注释被用户手动精简（如 HOLD_END/TAP_RIGHT 行内注释、playReelPressSound 的口径注释被删）——写代码注释点到为止，详细口径靠记忆文件
- 用户小重构习惯：会随手改局部变量名（bRight→bCorrect）、删多余空行，后续 Edit 前先 Grep 当前文本，不要依赖上次上下文

## 关联文件
| 角色 | 路径 |
|------|------|
| 音效配置表 | autocode/Sound.lua（10547~10568 钓鱼段，Comment=时机规格） |
| Wwise 管理器 | base/module/sound/wwiseManager.lua（WWISE_MANAGER，playEffectById/releaseAudio） |
| 旧音频管理器 | base/module/sound/soundManager.lua（SOUND_MANAGER，legacy 回退路径，勿混用） |
| 直接修改 | s1/panel/activity/act1105/{Act1105,Act1105Game,Act1105Settle}.lua |
| 面板基类销毁链 | base/module/fairyGUI/panel/base.lua:682 closeImmediate→release→onRelease→ReleaseFunc |
