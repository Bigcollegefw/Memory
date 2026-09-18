# chatLibrary.lua 模块结构图

> 源文件: `Assets/StreamingAssets/script/s6/panel/chat/chatLibrary.lua` (4723 行)
> 性质: **CHAT_DATA_MGR 的代理函数库**（非 OOP 类），全部 `function` 挂到全局命名空间 `CHAT_LIB`

## 怎么看图（PlantUML 插件用法）

1. VSCode 安装插件 `PlantUML`（jebbs.plantuml，你的环境已装）
2. 打开本目录下的 `.puml` 文件
3. **预览**: `Alt+D`（或命令面板 → `PlantUML: Preview Current Diagram`）
4. **导出 PNG/SVG**: 命令面板 → `PlantUML: Export Current Diagram` → 选格式
   - 渲染需要 **Java**（本地）或配置**在线服务器**（设置 `plantuml.render` 为 PlantUML Server）
   - 若预览报错，命令面板搜 `PlantUML: Set Server` 切到在线服务器即可，无需装 Java

## 两张图说明

### 1. `chatLibrary_overview.puml` — 总览
- chatLibrary 在系统中的位置（被谁调、代理谁）
- **11 个功能分区**（A 频道 / B 消息 / C 状态辅助）+ 每区的全部公开函数
- 模块级数据表常量、下游依赖关系
- 适合：快速定位「某个功能在哪个区、调用了哪些下游模块」

### 2. `chatLibrary_share_dispatch.puml` — 分享渲染分发体系
- 核心分发表 `SHARED_MSG_RENDERER` 的工作机制（eventType → 渲染器 → FGUI 组件）
- 40+ 渲染器按业务聚类（战报/武将/集合/联盟/活动/抽奖）
- 组件池复用机制（setComShare / GCOMPONENT_POOL）
- 适合：改分享卡片显示、加新分享类型时理解分发流程

## chatLibrary 整体结构速查（11 区）

| 分区 | 代表函数 | 行号区间 |
|---|---|---|
| A 频道查询/有效性 | `getChannel` `checkIsChannelIdValid` `isBlackMsg` | 10~176 |
| A 频道列表/成员 | `getChannelBaseInfo` `sortChannelIdList` `getGroupMemberList` | 504~813 |
| A 频道管理 | `createNewChannel` `overheadChannel` `setUnionChannelSilence` | 4128~4346 |
| A 特定频道 ID | `getWorldChannelId` `getUnionChatId` 等 16 个 | 4348~4478 |
| B 消息文本工具 | `truncatedText` `buildVoiceMsgTxt` `truncatedQuoteMsg` | 306~501, 2818 |
| B 消息查询 | `findMsg` `getLatestMsgList` `getChannelUnreadMsgCnt` | 2766~2810, 4116~4126, 4480~4490 |
| **B 分享渲染器** | `SHARED_MSG_RENDERER` + 40 个 `shareMsgRenderer_xxx` | **815~2744** ★ |
| B 消息列表渲染 | `setChatMsgList`（~960 行主入口） `sortChatMsgList` | 2747~4042 ★ |
| B 发送消息 | `checkCanSendMsg` `sendMsg` `tryShareMsg` | 4058~4114, 4492~4521 |
| C 红点/最新消息 | `getLatestChannelId` `checkHasCrossSrvChannelRp` | 186~304, 4624~4643 |
| C 檄文 XiWen | `trySetXiWenMsgList` `getXiWenMsgList` | 4523~4663 |
| C 清理/补全 | `clearMsgDataAndInputText` `forceReqPrivateChannelUserInfos` | 4665~4723 |

## 分享渲染器 → FGUI 组件 完整对应表

> 内层 `ComShare` 组件由每个 renderer 内部 `setComShare(msgObj, comChat, "Chat", "组件名")` 决定

| eventType | 渲染器 | 内层 FGUI 组件 |
|---|---|---|
| SHARE_FIGHT_REC | rec | ComWarMailShare |
| SHARE_GROUP_FREC | groupRec | ComWarMailShare |
| SHARE_FIGHT | fight | ComFightHelp |
| SHARE_HARM / SHARE_TAKE_HARM | shareHarm | (无内层, setMsgHarmInfo) |
| SHARE_HERO | hero | ComGetHeroShare (shareType=1) |
| SHARE_FORCE | troop | ComGetHeroShare (shareType=2) |
| SHARE_FORCE_PLAN | troopPlan | ComGetHeroShare (shareType=3) |
| SHARE_FIND_HERO / SHARE_WINEPUB_RWD | findHero | ComGetHeroShare (shareType=0) |
| SHARE_RALLY | rally | ComRallyShare / ComRallyNPCMonster |
| SHARE_WBOX | wbox | ComPSLJShare |
| SHARE_BLACK_MON_BAT | bmBattle | ComBlackMountain |
| SHARE_FIRST_OCC | firstOcc | ComFirstWin |
| SHARE_FIRST_KILL | firstKill | ComFirstWin |
| SHARE_FIRST_WIN_BANDIT | (firstKill 共用) | ComFirstWin |
| SHARE_GFLAG | gflag | ComUBuildShare |
| SHARE_UMARK | umark | ComUMarkShare |
| SHARE_CUNION | ucreate | ComUInviteShare |
| USE_UNION_STRATEGY | shareUnionStrategy | ComShareUStratagem |
| USE_UNION_WEATHER | shareUnionWeather | ComShareUStratagem |
| COLLECT_WORDS | collectWords | ComAct1010 |
| WUCHAO_ROOM | wuchao | ComShareAct1013 |
| SHARE_TRADER | shareTrade | ComShareAct1021 |
| SHARE_XNCAMP | shareMwBoss | ComShareAct1017 |
| SHARE_BOSS_ACT | shareActBoss | ComShareAct1022 |
| REQ_LOTTERY_WORD | reqLotteryWord | ComShareAct1033 |
| GIFT_LOTTERY_WORD | giftLotteryWord | ComShareAct1033Send |
| DRAW_LOTTERY_WORD | drawLotteryWord | (直接改 comChat, 无内层) |
| DRAW_FIRST_PRIZE | drawFirstPrize | (直接改 comChat, 无内层) |
| SEND_LOTTERY_WORD | sendLotteryWord | ComShareAct1033SendExtra |
| RECEIVE_LOTTERY_WORD | receiveLotteryWord | ComShareAct1033SendThank |
| REQ/GIFT/DRAW/SEND/RECEIVE_LUNAR_WORD (×6) | lunarWord 系列 | ComShareAct1069 系列 |
| REQ_DRUG_GIFT | reqJobGift | ComShareYaoHe |
| GIVE_DRUG_GIFT | giveJobGift | ComShareYaoHeSendExtra |
| SEND_RED_ENVELOPE | redpacket | ComRedEnvelope |
| SKIN_SHOP_GIVE | skinShopGive | ComGiftHeroCard |
| RIDDLE_HELP | riddle | ComPuzzleShare / ComPuzzleShare2 |
| HORN | shareManifesto | refreshChatXiWenItem (ComXiWen 外层) |
| ZHULU_ROOM_INVITE | zhuluInvite | ComShareChessWar |

## 外层 Provider 决定的 ComChat 模板（`getSharedMsgComChatProvider`）

| 条件 | 外层 ComChat |
|---|---|
| isSysStrategy/isSysWeather 且 World 频道 | ComUStraShare |
| isShareUcardMsg | ComGiveGift |
| isShareHarmMsg / isShareTakeHarmMsg | ComBattleAchievement |
| DRAW_LOTTERY_WORD | ComAct1033Share |
| DRAW_FIRST_PRIZE | ComAct1033ShareAll |
| DRAW_LUNAR_WORD | ComAct1069Share |
| DRAW_LUNAR_WORD_FIRST | ComAct1069ShareAll |
| HORN | ComXiWen |
| 其它分享（默认） | ComChatShare |

## 备注

- chatLibrary 是**函数库不是类**，所以本图用「模块/分区/函数清单 + 依赖」而非传统类继承图。
- 若要进一步细化某个区（如把 `setChatMsgList` 960 行拆成子调用图），可在此基础上新建 `.puml`。
- 本图基于 s6 版本 chatLibrary.lua；项目代码跨赛季通用，s1~s9/s1001 结构一致。
