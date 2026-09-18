---
project: riddle
date: 2026-07-28
seasons: s1~s9, s1001 通用
description: Act1076/1084 谜题活动适配新 riddle 协议（userAnswered/useHelpCnt/submit 回传选择+正解），求助分享统一到 RIDDLE_HELP 按 actId 分发
related_projects:
  - project_ui_panel_pattern
---

# 谜题活动 Act1076/Act1084 - 协议适配 + 求助分享合并

## 本次任务
服务端改造 riddle 协议（不再下发对错、求助次数改"已使用"、submit 回传选择+正解），1076/1084 两个谜题活动都要适配；同时把两个活动的求助分享从各自通道（lantern / workers_day）统一到 `s_riddle_help`，服务端广播统一用 `RIDDLE_HELP(67)` + `extraArgs.actId`，客户端按 actId 区分渲染。改动已同步全赛季。

## 背景：服务端协议变更（riddle 协议套件）
- `lriddle_questions_info` 表：删 `correctAnswered`/`wrongAnswered`，改 `userAnswered`（-1=未答，否则=用户选的选项 id）。**对错改客户端算**。
- `c_riddle_start` 返回：`helpCount`（剩余） → `useHelpCnt`（已使用）。剩余 = 配置上限 - useHelpCnt。
- `c_riddle_submit` 返回：`(questionIndex, clickedAnswerId, correctAnswer)`。客户端 `clickedAnswerId == correctAnswer` 判等。
- 1084（原 workers_day_riddle 协议套件）整体迁到 riddle 协议（c_riddle_start/submit/info/finish/help）。

## 改动文件（全赛季同构，以 s9 为例）
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | s*/panel/activity/Act1076Puzzle.lua | convertQuestions 用 userAnswered+配置 CorrectAnswer 算对错；c_riddle_start 签名 useHelpCnt；helpCount=HELP_CNT-useHelpCnt；submit 判等；setPuzzle 用 isAnswered/isCorrect/isWrong；n13 setQuestionId(info.question)+setActId |
| 改 | s*/panel/activity/Act1084Puzzle.lua | 同上适配 + 从 workers_day 协议迁到 riddle；n13 改用 RIDDLE_HELP(67) 发送，setQuestionId(info.rawQuestion)+setActId |
| 改 | s*/panel/chat/chatMsgSendArgs.lua | clsSendLanternRiddleHelp 加 setActId/getActId，send() 改调 s_riddle_help(actId, questionId, ...)；删 clsSendWorkersDayRiddleHelp + EVENT_CONF[68] |
| 改 | s*/panel/chat/chatLibrary.lua | 合并 shareMsgRenderer_act1076/act1084 → shareMsgRenderer_riddle（RIDDLE_SHARE_CONF 按 actId 分发）；LATEST_SHARED_MSG[67] 按 actId 区分摘要；SHARED_MSG_RENDERER[67] 指向合并 renderer，删 [68] |
| 改 | s1/common/const.lua | IGNORE_CHAT_CD_EVENT 保留 RIDDLE_HELP（1084 也用 67，免 CD 已覆盖） |

## 关键决策

### 1. 对错判断从服务端下发改客户端算
- **选了**：convertQuestions 用 userAnswered 对比配置表 CorrectAnswer，算出 isAnswered/isCorrect/isWrong 存进 self._questions
- **原因**：服务端新协议只下发用户选择，不再下发对错
- **关键**：question id 就是配置表 Puzzle 表的 key，`puzzleData[info.question].CorrectAnswer` 直接查

### 2. 求助分享：两活动合并到 RIDDLE_HELP，按 actId 区分
- **选了**：服务端广播统一用 RIDDLE_HELP(67) + extraArgs.actId；客户端 RIDDLE_SHARE_CONF[actId] 配置表分发
- **没选**：服务端按活动用不同 eventType 广播（67/68）——服务端说"返回一样"，只给 67
- **没选**：靠 questionId/optionList 区分活动——1076/1084 的 id 空间重叠（question 1~165、answer 部分重叠），不可靠
- **关键**：actId=81(1076) / 99(1084)（s9 实例 id，硬编码在 RIDDLE_SHARE_CONF 和 LATEST_SHARED_MSG 两处）

### 3. 1076/1084 渲染约定差异（历史遗留，合并后统一）
- 旧 act1076 renderer：questionId 直接 setTextById（期望 LanguageID）→ n13 传 info.question
- 旧 act1084 renderer：getQuestionId(questionId).LanguageID 查表（期望 raw id）→ n13 传 info.rawQuestion
- 合并后统一：都用查表 + raw id（n13 都传 rawQuestion，renderer 都查表）

## 可复用模式

### 谜题对错客户端判断
```lua
local correctAnswer = puzzleData[info.question].CorrectAnswer  -- 配置表查正解
local userAnswered = info.userAnswered                          -- 服务端只给用户选择
local isAnswered = userAnswered ~= -1
entry.isCorrect = isAnswered and userAnswered == correctAnswer
entry.isWrong   = isAnswered and userAnswered ~= correctAnswer
```

### 聊天分享按 actId 分发（多活动共用一个 CHAT_EVENT）
```lua
local RIDDLE_SHARE_CONF = {
    [81] = { DATA=DATA_ACTIVITY_1076, template="ComPuzzleShare",  titleList=TLTLE_LIST,   actConst=CONST.ACT_CM_ATT_ID   },
    [99] = { DATA=DATA_ACTIVITY_1084, template="ComPuzzleShare2", titleList=TLTLE_LIST_2, actConst=CONST.ACT_CM_ATT_ID_2 },
}
local function shareMsgRenderer_riddle(msgObj, comChat)
    local conf = RIDDLE_SHARE_CONF[msgObj:getExtendArgs().actId]
    if not conf then return end
    -- 用 conf.DATA / conf.template / conf.titleList / conf.actConst
end
-- SHARED_MSG_RENDERER[67] = shareMsgRenderer_riddle
```

### 聊天分享 extraArgs 来源
- `msgObj:getExtendArgs()` = `COMMON_FUNC.unserialize(self._extendStr)`
- extraArgs 由**服务端广播时**拼进 _extendStr（序列化字符串），客户端反序列化
- 发送端只 setXxx，服务端按 actId+questionId 查配置拼 extraArgs（questionId/optionList/theme）广播

### chatMsgSendArgs 发送类 get/set 两种写法
- 声明式 getGSConfigs（框架自动生成 getXxx/setXxx/reset）：`return { {argsName="planIdx", defaultVal=...} }`
- 手写：`function cls:setActId(v) self._actId = v end`。注意 reset() 只清 getGSConfigs 声明的字段，手写的 _actId 残留（但池化复用下次 set 会覆盖，安全）

## 注意事项 / 踩坑

- **复制粘贴改类名坑**：在 clsSendWorkersDayRiddleHelp 区块加方法，函数前缀误写成 clsSendLanternRiddleHelp → WorkersDay 实例调不到（setActId nil 报错）。改完务必 grep 类名确认。
- **extraArgs 字段结构不匹配**：服务端传 `optionList`（数组），renderer 读 `extraArgs["option"..idx]`（option1/2/3）→ nil → getAnswerId(nil) → nil.LanguageID 崩，**连锁中断整个 renderer**（for 循环后的题目也空）。多活动共用 renderer 必须统一字段名。
- **eventType 路由 vs actId 区分**：SHARED_MSG_RENDERER 按 eventType 选 renderer。若多活动共用一个 eventType，renderer 内必须按 extraArgs.actId 再分流。
- **actId 硬编码**：RIDDLE_SHARE_CONF[81/99]、LATEST_SHARED_MSG[67] 里 `actId==99` 都是硬编码。活动实例 id 变了两处都要改。更稳是让服务端带活动类型（actType=1076/1084）。
- **混合缩进**：Act1076Puzzle/Act1084Puzzle 函数体（convertQuestions/setPuzzle）是空格，regEvents 回调用 tab。Edit 大块替换用空格，小改用不含行首缩进的唯一子串替换。
- **答题提交参数**：s_riddle_submit 发的是选项 raw id（不是 LanguageID）。
- **求助剩余次数**：服务端给 useHelpCnt（已用），客户端算剩余 = HELP_CNT（配置 Const[3]）- useHelpCnt。
- **`c_riddle_submit` 回调里 isCorrect 原是 bug**：旧代码 `if isCorrect then` 但 isCorrect 从未定义，永远走 else。适配时补 `local isCorrect = clickedAnswerId == correctAnswer`。

## 遗留 / 后续

- [ ] actId 硬编码（81/99）可改为服务端带 actType（更稳）
- [ ] 若全赛季都已迁移完，`const.lua` 的 `WORKERS_DAY_RIDDLE_HELP=68` 常量可考虑删除（确认无引用后）

## 关联文件
| 角色 | 路径 |
|------|------|
| 答题面板 | s*/panel/activity/Act1076Puzzle.lua、Act1084Puzzle.lua |
| 主面板 | s*/panel/activity/Act1076.lua、Act1084.lua |
| 配置表 | autocode/ActReward/Act1076.lua、Act1084.lua（Puzzle/Const/QuestionID/AnswerID） |
| 协议 | s*/common/protocol/activity/riddle/（c_riddle_start/submit/info/finish/help.pto + s_riddle_help.pto）、tbl/lriddle_questions_info.tbl |
| 聊天发送类 | s*/panel/chat/chatMsgSendArgs.lua（clsSendLanternRiddleHelp, EVENT_CONF） |
| 聊天渲染 | s*/panel/chat/chatLibrary.lua（shareMsgRenderer_riddle, RIDDLE_SHARE_CONF, SHARED_MSG_RENDERER, LATEST_SHARED_MSG） |
| 聊天消息基类 | s*/module/chat/chatMessage.lua（getExtendArgs=unserialize _extendStr, shareMsgTbl） |
| 常量 | s1/common/const.lua（CHAT_EVENT, IGNORE_CHAT_CD_EVENT） |
