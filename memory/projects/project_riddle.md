# 谜题活动（Act1076 / Act1084）通用经验

> 猜谜答题活动。1076 是 riddle，1084 原 workers_day_riddle（已迁到 riddle，改动已同步全赛季）。两活动结构同构：配置表/协议/面板/求助分享链路一致，只是 id 空间不同。
> 相关会话详见底部。

## 核心文件（全赛季同构，以 s9 为例）
- 答题面板：`s9/panel/activity/Act1076Puzzle.lua`、`Act1084Puzzle.lua`（PANEL_WINDOW 派生）
- 主面板：`Act1076.lua`、`Act1084.lua`（PANEL_SUB_COM 派生，签到/主题入口/剩余次数）
- 配置表：`autocode/ActReward/Act1076.lua`、`Act1084.lua`（模块名 DATA_ACTIVITY_1076 / DATA_ACTIVITY_1084）
- 协议：`s9/common/protocol/activity/riddle/`（c_riddle_start/submit/info/finish/help）
- 题目表结构：`s9/common/protocol/tbl/lriddle_questions_info.tbl`

## 配置表结构（DATA_ACTIVITY_1076 / 1084）
- `Puzzle1/Puzzle2/Puzzle3`：每主题题目表，key=question id，字段 `CorrectAnswer / WrongAnswer1 / WrongAnswer2 / Question`
- `QuestionID[questionId].LanguageID`：题目多语言 id
- `AnswerID[answerId].LanguageID`：选项多语言 id
- `Const`：[1]签到次数 [2]题数 [3]求助上限 [4/5/6]主题多语言id [7]主题数
- 关键函数：
  - `getConstValue(id)` → Const[id].Value1
  - `getPuzzle(theme)` → Puzzle{theme}.Content
  - `getQuestionId(id)` / `getAnswerId(id)`

## 协议结构（riddle 套件）
- `c_riddle_start` 回：(theme, questionTbl=lriddle_questions_info, useHelpCnt, ret)
- `lriddle_questions_info`：`{question, userAnswered(-1=未答), optionList[number0]}` — **只下发用户选择，对错客户端算**
- `c_riddle_submit` 回：(questionIndex, clickedAnswerId, correctAnswer) — 服务端回传"用户选择+正解"，客户端 `clicked==correct` 判等
- `c_riddle_info` 回：(canCheckIn, dailyCount, remainAttempts, inProgress=lriddle_them_status)
- `s_riddle_help` 发送：(actId, questionId, chatTypeList, privateList, chatIdList) — **注意第一个是 actId**
- `c_riddle_help` 广播：extraArgs=`{actId, questionId, optionList, theme}`（服务端拼进 `_extendStr`）

## 求助分享链路（合并后）
```
n13 → constructEventMsgSendArgs(RIDDLE_HELP=67)
   → EVENT_CONF[67]=clsSendLanternRiddleHelp
   → setQuestionId(rawQuestion) + setActId(actId)
   → send() → for_caller.s_riddle_help(actId, questionId, cts, pl, gl)
服务端按 actId 查配置拼 extraArgs → 广播 c_riddle_help(_extendStr={actId,questionId,optionList,theme})
客户端 SHARED_MSG_RENDERER[67]=shareMsgRenderer_riddle
   → RIDDLE_SHARE_CONF[extraArgs.actId] 选 DATA/template/titleList/actConst 渲染
```

## actId（实例 id 硬编码，s9 的值如下）
- 1076 → actId = 81
- 1084 → actId = 99

## 踩坑速查
- 服务端 extraArgs 用数组 `optionList[1/2/3]`，不是 `option1/option2/option3`，renderer 读错会 nil 崩并连锁中断整段渲染
- 多活动共用一个 CHAT_EVENT 时，renderer 内必须按 `extraArgs.actId` 再分流（eventType 路由不够）
- chatMsgSendArgs 发送类：getGSConfigs 声明式自动生成 get/set；手写的字段不被 reset() 清，但池化复用下次 set 覆盖即安全
- `for_caller.s_riddle_help` 第一参是 actId，比 lantern/workers_day 旧协议多一个参数，send() 要补

## 相关会话
- [riddle_2026-07-28_protocol_adapt_share_merge.md](../sessions/riddle_2026-07-28_protocol_adapt_share_merge.md) — riddle 协议适配（userAnswered/useHelpCnt/submit 回传选择+正解）+ 求助分享两活动合并到 RIDDLE_HELP 按 actId 分发（全赛季通用）
