---
project: chat_share
description: 聊天分享全链路接入清单：五注册点(协议/发送类/白名单/渲染器/小窗文案)、服务端 extendStr 协作口径、FGUI 组件惯例、弹窗背景三态
---

# 聊天分享接入 (机制 s1~s9+s1001 通用)

> 2026-09-07 建立，源自 Act1105 钓鱼图鉴分享实施（s9）。任何「分享到聊天频道」功能照本清单接入，载体示例均为钓鱼(SHARE_FISH=72)。

## 五注册点清单（漏一个整条链断）

按依赖顺序（先叶子后入口），全在目标赛季目录下：

| # | 文件 | 改什么 | 漏了的现象 |
|---|------|--------|-----------|
| 0 | `s1/common/const.lua` CHAT_EVENT 表 | 占位事件号（全赛季共享一份） | — |
| 1 | `common/protocol/<模块>/s_share_xxx.pto` + netpconf.lua 注册 | 业务id + chatTypeList/privateList/chatIdList 三渠道数组 | 发不出去 |
| 2 | `panel/chat/chatMsgSendArgs.lua` | clsXxx(clsEvent:Inherit) 三件套 + EVENT_CONF 注册 | constructEventMsgSendArgs 查表崩 |
| 3 | `module/chat/chatMessage.lua` shareMsgTbl | `+事件号 = true` | isSharedMsg()=false，**渲染器根本不被调用**（静默失败） |
| 4 | `panel/chat/chatLibrary.lua` | shareMsgRenderer_xxx(local) + SHARED_MSG_RENDERER 注册 | 聊天流里不渲染卡片 |
| 5 | `chatLibrary.lua` LATEST_SHARED_MSG | 事件号→文案函数 | 主界面小窗显示「[未知分享]」(33973) |

## 发送链路（入口按钮侧）

```lua
if not CHAT_LIB.isChatDataReady() then TELLME_BASE.normalById(37403) return end
local sendArgs = CHAT_MSG_SEND_ARGS.constructEventMsgSendArgs(COMMON_CONST.CHAT_EVENT.XXX)
sendArgs:setYyyId(业务id)   -- GSConfigs argsName 自动生成 setter(registGSFuncs)
PANEL.create(nil, "CHAT_SHARE", sendArgs, {})  -- 通用选频道面板，零改动
```
CHAT_SHARE 选完频道 → `CHAT_LIB.sendMsg({sendArgs})` → clsXxx:send() 渠道遍历(WORLD/UNION/LEAGUE/AREA/PRIVATE/GROUP/UNIONGROUP/UNDEFINED→cts/pl/gl) → `for_caller.s_share_xxx(id, cts, pl, gl)`。for_caller 是动态代理（base/initnetwork.lua __index），netpconf 注册即可调。

## 服务端协作口径（联调对齐点）

- **extendStr 由服务端打包**：客户端发送协议只传业务 id，服务端查库后序列化业务数据进 extendStr 推通用聊天消息。客户端读 `msgObj:getExtendArgs()`（= unserialize(_extendStr)）
- **srvId**：通用消息顶层字段（chatMessage.lua `_serverId = msgInfo.srvId`，getter `getServerId()`）——分享弹窗显示「分享者的服」的唯一正规来源（跨服 LEAGUE 频道必须）。服务端不下发时 fallback 自己服名：本服频道恒等正确，跨服频道不准
- **weight 类数值 ×100 定点**惯例（服务端字段），客户端 /100 归一
- **可推导数据客户端自算**：如评分=floor(Rarity.Score×(1+weight/maxWeight)+0.5)——与图鉴 Book.getFishScore 同式，保证两边显示一致
- 通用 s_normal_share 只有 msg 字符串，**承载不了结构化卡片数据**，卡片分享必须专用协议

## FGUI 组件惯例

- **聊天卡片组件放 Chat 包**（如 ComAct1105FishShare：鱼图/名称/稀有度 ctrl/评分/标记 ctrl/OpenTouch 热区），外层气泡默认 ComChatShare（getSharedMsgComChatProvider 定）
- **详情弹窗放业务包**（如 Act1105 包 FishShare = labelTitlePanel 标题栏 + n23 内卡 ComFishShare），新 panel 文件 + Conf 注册
- **isSelf 模式**：弹窗 ctrl `share[我的分享,别人的分享]`，值取 `msgObj:isRelationSelf()`；玩家信息行 = 服名/玩家名文本 + 头像按钮（`UI_FUNCLIB.setComPlayerIcon(getWidgetChild(btn,"n15"), gender, icon)`）
- **通用分享按钮**（带 ctrl `shareType[游戏内,qq,微信,ios分享,下载,facebook,DC,Naver]`）：游戏内频道分享 = `setControllerIndex("shareType", 0)`，参考 chatLibrary shareMsgRenderer_findHero
- **卡片 vs 弹窗字段可能不一致**：需求文档文字/卡片组件/弹窗组件三方对不上时，以 FGUI 组件为准（字段各查各的）

## 弹窗背景（FULL_SCREEN 面板 Conf 三态）

fullScreenPanel.lua tryUpdateBlur：
- **默认**（无标志）：blur=true opaque=false → 截主场景+高斯模糊+压暗 = 弹窗标准效果（RECRUIT_SHARE 同款）
- **notBlur=true**：不模糊且 opaque=true → **藏掉底下所有界面**，组件必须自带全屏底图否则黑屏（玩法全屏界面 FISHERY/GAME/BOOK 用）
- **transparent=true**：与主界面共存、清晰不模糊（HUD 类）

## 小窗文案惯例

LATEST_SHARED_MSG（chatLibrary.lua ~323）：活动类分享用 `getStringById(35876, 活动名id)` → 蓝色「[活动·%s]」；带参数的照 SHARE_RALLY 用 msgObj:getExtendArgs() 拼。消费链：Main.listChatPage ← chatTabController.lua getLatestTextMsgList ← latestTextMsg_sharedMsg ← LATEST_SHARED_MSG。

## 相关会话

- [chat_share_2026-09-07_act1105_fish_share_full_chain.md](../sessions/chat_share_2026-09-07_act1105_fish_share_full_chain.md) — 钓鱼图鉴分享全链路首发：五注册点+联调修复+notBlur 黑屏排查
