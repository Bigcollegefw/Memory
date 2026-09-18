# 问卷系统（Questionnaire 问卷星）通用经验

> 外部问卷调研系统：问卷以**邮件**形式下发 + 主界面 btnQuestion 入口。问卷本体是问卷星(wjx.cn)网页，客户端只做三件事：拉列表控制入口显隐、用系统浏览器打开外链、玩家手动点领邮件附件。**作答结果由问卷平台/运营后台回调游戏服务器，客户端全程不参与、不发任何 HTTP**。s1~s9+s1001 全赛季同构。
> 易混淆：本模块 ≠ 谜题活动 riddle(Act1076/1084，见 project_riddle.md) ≠ chenQing 旅行剧情问答(QuesDialogue，无奖励协议)。搜代码用英文关键词 questionnaire/questionaire。

## 核心文件（全赛季同构，以 s9 为例）
- 配置表：`autocode/Question.lua`（模块名 DATA_QUESTION，客户端/服务端共用）
- 外链打开：`base/module/funclib.lua` `openQuestionUrl(qid)`
- 邮件模块：`s9/module/mail/base.lua`（getDetailData 问卷拼奖励预览 L374-378 / reqShowMailDetail 查作答状态 L434-455 / gotMailItem L584-585）
- 邮件 UI：`s9/panel/mail/MailList.lua` `updateMailDetail_ques` L649-683
- 主界面入口：`s9/panel/main/MainRightUp.lua`（发 s_req_questionnaire L232/L359、收 c_req_questionnaire L404、updateQuesList L291）
- 协议：`s9/common/protocol/questionnaire/`（s_req_questionnaire / s_check_can_answer_ques）、下发表 `tbl/questionaire_info.tbl`

## Question 配置表结构
- `ServerGroup` sheet：srvGroupId → 用哪个 sheet（4/5/6=Ticket 大陆/周版本，7/8=TicketUj 港台，9=TicketKR 韩国，兜底 "Ticket"）
- 各 Ticket/TicketUj/TicketKR sheet 每行字段：`QId / URL(问卷星链接) / Reward(奖励，客户端仅展示) / Season / Suspend / Type / Time / ParamTbl2(按开服天数的时间窗)`
- `__init__` 有 `isClientG` 分支——同一份表客户端和服务端都会加载
- 关键函数：`getUrlByQid / getQuesInfo / getRewardByQid / getQidTblByTriggerType / isSuspend / checkInBlackList`

## 邮件链路（MAIL_SUB_TYPE.QUESTIONNAIRE）
```
打开邮件详情 → reqShowMailDetail (CONTROL_FLOW 两步)
  ① s_req_mail_detail → c_req_mail_detail
     └ base.lua:374-378 问卷邮件 rewardList 为空时：
        preRewardList = DATA_QUESTION.getRewardByQid(paramTbl.qid)  -- 仅奖励预览图
        questionId = paramTbl.qid
  ② 问卷子类型补发 s_check_can_answer_ques(qid) → c_check_can_answer_ques(sid, ret)
     └ data.answeredQues = not ret   -- 作答状态完全以服务端为准
按钮 n8 二选一 (MailList.lua:675-681)：
  未答   → FUNCLIB.openQuestionUrl(qid)   -- 跳系统浏览器
  已答且有奖未领 → mailObj:gotMailItem() → for_caller.s_got_mail_item(mailType, {mailId})
                                              -- 与领普通邮件附件同一条协议，无问卷专用领奖协议
```

## 主界面链路（btnQuestion）
- MainRightUp 发 `s_req_questionnaire` → 收 `c_req_questionnaire(quesList)` → `updateQuesList`：getValidQuesList 过滤 + 建更新定时器 + 红点(updateQuesRp/hasQuesRp) + 折叠态刷新。只管入口显隐/红点，不涉及领奖。

## 外链与后台回调（排查"发奖请求是谁发的"结论）
- 外链格式：`{URL}?sojumpparm={userId}-{serverId}-{qid}-{cchId}`，`UnityEngine.Application.OpenURL` 打开（连游戏内 webview 都不是）
- 玩家在问卷星网页提交后，**问卷平台/运营后台拿 sojumpparm 四元组回调游戏服务器后台**（服务器间调用）——服务端日志里看到的"后台发奖请求"即来源于此，不是客户端发的
- 客户端全链路只有 2 条游戏内 socket 协议：`s_check_can_answer_ques`（查状态）、`s_got_mail_item`（手动领件）
- 奖励实际发放内容是服务端组好的邮件附件；Question 表 Reward 客户端只做预览展示

## 相关会话
- 无（2026-09-13 纯研究排查，用户指示精简为 L2 经验不落 session）
