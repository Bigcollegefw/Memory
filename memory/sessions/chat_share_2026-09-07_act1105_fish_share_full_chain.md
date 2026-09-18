---
project: chat_share
date: 2026-09-07
seasons: 机制 s1~s9+s1001 通用，本次实施 s9
description: Act1105 钓鱼图鉴分享到聊天全链路：五注册点首次打通 + 联调修复(score自算/srvId fallback/小窗文案) + 弹窗 notBlur 黑屏排查
related_projects:
  - project_chat_share
  - project_act1105_fishing
---

# 聊天分享 Act1105 钓鱼图鉴 (s9) - 全链路实施

## 本次任务
图鉴详情 ComFishInfo n62【分享】→ CHAT_SHARE 选频道 → 聊天流卡片(ComAct1105FishShare) → 点卡片弹 FishShare 详情窗，全链路客户端实现并联调通过（服务端 extendStr 实测 {fishId,weight,isRare,count}，chatEvent=72）。

## 改动文件（全部 s9，已逐处重读核实）
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 已存在 | s1/common/const.lua:811 | CHAT_EVENT.SHARE_FISH=72 占位（非本次加） |
| 已存在 | common/protocol/activity/fishing/s_share_fish.pto + netpconf:29730 | 协议已备(fishId+三渠道)（非本次加） |
| 新建 | s9/panel/activity/act1105/Act1105FishShare.lua | 弹窗面板：share[我的/别人的]+n23 ComFishShare 内卡+n92 头像 |
| Edit | s9/panel/Conf.lua:384 | 注册 ACT_1105_FISH_SHARE（FishShare 组件，**无 notBlur**） |
| Edit | s9/panel/chat/chatMsgSendArgs.lua:680 | clsShareFish 类 + EVENT_CONF 注册 |
| Edit | s9/module/chat/chatMessage.lua:383 | shareMsgTbl 白名单 +SHARE_FISH |
| Edit | s9/panel/chat/chatLibrary.lua:2689 | shareMsgRenderer_fish + SHARED_MSG_RENDERER 注册 |
| Edit | s9/panel/chat/chatLibrary.lua:426 | LATEST_SHARED_MSG 小窗文案（35876+111333→[活动·钓鱼大赛]） |
| Edit | s9/panel/activity/act1105/Act1105Book.lua:109,239,256 | shareCurFish + n62 接线（未解锁隐藏/已解锁 shareType=0） |

## 关键决策
### score 不让服务端补，客户端算
- **选了**: 渲染器内 `floor(Rarity.Score×(1+weight/maxWeight)+0.5)`（与 Book.getFishScore 同式）
- **原因**: 评分公式需求本就规定客户端算；公式只与鱼种+重量相关与玩家无关，别人的分享同样成立；避免图鉴面板与卡片同鱼不同分
- **没选**: 服务端 extendStr 带 score（多一个对齐点无收益）

### serverName 取值链 srvId→extendStr 兜底→自己服名
- **选了**: `msgObj:getServerId() or extraArgs.serverId or extraArgs.srvId`，全空 fallback `USER_DATA_MGR.getInst():getServerName()`
- **原因**: 弹窗显示的是「分享者的服」非「自己的服」——本服频道两者恒等（fallback 恒对），跨服 LEAGUE 频道只有消息能带（ChatShare 渠道过滤表未排除 LEAGUE）；srvId 是通用消息顶层字段，服务端补不补都降级可用
- **没选**: 强制服务端必填 srvId（非阻塞项，跨服场景才需要）

### 卡片字段以 FGUI 组件为准（图文矛盾的解法）
- 需求 D64 文字说卡片含「最重记录+钓获次数」，mockup 卡片画「重量+评分」，实体组件 ComAct1105FishShare=鱼图/名/稀有度/评分/标记（无重量无次数），弹窗 ComFishShare=重量+评分+玩家行。结论：卡片与弹窗是两个 UI 各查各的，文档字段口径只对应图鉴面板

### n62 标记仅用「珍稀个体」
- ComAct1105FishShare n26 ctrl[新发现,新纪录,珍稀个体]：图鉴分享无结算语境，isRare→type=2 显示、否则 setVisible(false)（组件无隐藏态控制器）

## 踩坑记录
- **shareMsgTbl 白名单是静默失败点**：不加白名单不报错不渲染，聊天流直接不出现该消息
- **LATEST_SHARED_MSG 是第五注册点**：小窗显示「[未知分享]」才发现，聊天主面板卡片与小窗文字是两张独立表
- **FULL_SCREEN 弹窗误配 notBlur=true → 整屏黑**：notBlur 会 opaque 隐藏底下所有界面，组件无全屏底图即黑屏；弹窗类照 RECRUIT_SHARE 不配任何标志（默认模糊背景）
- **Edit 锚点 tab 数**：chatLibrary 渲染器插入失败一次，根因锚点行 tab 数与实际不符（顶格 end + 唯一 local SHARED_MSG_RENDERER 行重试成功）
- **服务端 weight ×100 定点**实测确认（444=4.44kg），与 c_req_collection_info 口径一致

## 可复用片段
渲染器骨架（照此复制改名）：
```lua
local function shareMsgRenderer_xxx(msgObj, comChat)
	local comShare = setComShare(msgObj, comChat, "Chat", "ComXxxShare")
	local extraArgs = msgObj:getExtendArgs() or {}
	-- 填字段 + OpenTouch:setTouchUpFunc(function() PANEL.create(nil,"XXX_SHARE",data,{isSelf=msgObj:isRelationSelf(),...}) end)
end
```
发送入口骨架：
```lua
local sendArgs = CHAT_MSG_SEND_ARGS.constructEventMsgSendArgs(COMMON_CONST.CHAT_EVENT.XXX)
sendArgs:setYyyId(id)
PANEL.create(nil, "CHAT_SHARE", sendArgs, {})
```

## 关联文件
| 角色 | 路径 |
|------|------|
| 渲染器+小窗文案 | Assets/StreamingAssets/script/s9/panel/chat/chatLibrary.lua |
| 发送类+分发表 | Assets/StreamingAssets/script/s9/panel/chat/chatMsgSendArgs.lua |
| 消息对象+白名单 | Assets/StreamingAssets/script/s9/module/chat/chatMessage.lua |
| 弹窗面板 | Assets/StreamingAssets/script/s9/panel/activity/act1105/Act1105FishShare.lua |
| 面板注册 | Assets/StreamingAssets/script/s9/panel/Conf.lua |
| 协议 | Assets/StreamingAssets/script/s9/common/protocol/activity/fishing/s_share_fish.pto |
| 机制总览图 | .claude/memory/diagrams/chatLibrary/ |
| 需求快照 | .claude/requirements/D-1105-钓鱼小游戏.md |
