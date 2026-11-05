---
project: act1105_fishing
description: D-1105 钓鱼小游戏（周年庆 QTE 溜鱼）：页面地图、协议全家、配置表、FGUI 组件映射、玩法状态机、评分公式
---

# 钓鱼小游戏 Act1105 (s9)

> 2026-08-25 建立。需求源 `.claude/requirements/D-1105-钓鱼小游戏.md`（D-1105.xlsx 分析，含交互图红字转录）。活动主体在 **s9**（s8 有过时同源版）。周年庆活动，Act1070 小游戏改造而来。

## 页面地图

| 面板注册名 | 文件 (s9/panel/activity/act1105/) | FGUI 组件 | 基类 | Conf 标志 |
|---|---|---|---|---|
| ACT_1105 | Act1105.lua | Act1105 | SUB_COM | 活动聚合框架嵌入 |
| ACT_1105_FISHERY | Act1105Fishery.lua | FisherySelect | FULL_SCREEN | notBlur |
| ACT_1105_GAME | Act1105Game.lua | Game | FULL_SCREEN | notBlur |
| ACT_1105_BOOK | Act1105Book.lua | FisheryBook | FULL_SCREEN | notBlur |
| ACT_1105_RANK | Act1105Rank.lua | Rank | WINDOW | |
| ACT_1105_TASK | Act1105Task.lua | Task | WINDOW | |
| ACT_1105_SETTLE | Act1105Settle.lua | SettlementSuccess | WINDOW | notMaskTouch |
| ACT_1105_MENU | Act1105Menu.lua | ComMenu | WINDOW | notMaskTouch |

流程: 主面板 n95【前往垂钓】→ 渔场选择 btnChoose → s_start_fish → c_start_fish(isRare) → Game 四态 → s_settle_fish(isSuc) → c_settle_fish(fishId,weight) → 结算(state 控制器切成功/失败) → btnRegame 重开(重发 s_start_fish)/btnChoose 返回渔场。

## 协议全家（s9/common/protocol/activity/fishing/）

| 协议 | 载荷 | 用途 |
|---|---|---|
| s_start_fish(c 渔场id) / c_start_fish(isRare) | 抛竿 → 难度等级(Rarity 下标)，服务端此刻扣次数开局 | Game btnPaoGan 发/收回包开咬钩；**DataMgr 监听回包本地扣 _playCnt**(2026-09-18 弱网直显)；**Menu.btnExit 条件 `_state~=0 or _casting` 补 settle(0)** 防弱网局悬挂 |
| s_settle_fish(isSuc) / c_settle_fish(fishId, weight) | 成败标记 → 服务端 roll 鱼重回传 | INVALID_ID(-1)/INVALID_WEIGHT(-1) 哨兵=失败；weight ×1000 定点(2026-09-11) |
| s_req_fish_info / c_req_fish_info(**playCnt**, taskList{taskType,progress,isFinish,isGot}) | 每日任务+今日剩余钓鱼次数（2026-09-01 由 s_req_fish_task_info 改名；playCnt 是第一参，监听回调签名要顺移） | playCnt=剩余次数直显；Fishery/Settle 标题、Task 面板、红点共用 |
| s_rec_fish_task_rwd() / c_rec_collection_rwd(taskType) | 领任务奖（无参，服务端按可领发放） | 领完重拉 info |
| s_req_collection_info / c_req_collection_info(colloctionList{fishId,weight,count}, bookRwd[], **totalScore**) | 图鉴数据+已领奖励档+图鉴总分 | bookRwd 是数组；**weight ×1000 定点、totalScore 第三参服务端直读**(2026-09-11 起，推翻 09-01 的 ×100 口径)；分享消息 weight 由服务端组装(客户端只发 fishId)，chatLibrary 分享卡同步 ÷1000 |
| s_rec_collection_rwd(taskType) | 领图鉴进度奖（BookTask 行 key） | |
| s_req_fishing_rank / c_fishing_rank_begin(userRank,userScore,userUpTime) / c_fishing_rank(rankList) / c_fishing_rank_end | 重量榜三段式 | 同 Act1070Rank 模式；fishing_rank 含 unionName |

## 配置表 autocode/ActReward/Act1105.lua（DATA_ACTIVITY_1105.GetContent）

- **Fishery**: 1001 汉水渔渡(OpenDays={}) / 1002 赤壁江湾(第2/4/6天关) / 1003 锦江深潭(第1/3/5天关)。OpenDays 稀疏表只标关闭天，key=**活动开启第N天**（getActDayIndex 从主面板 _startTime 算，floor(Δ/86400)+1，startTime≤0 防御返回1）
- **Fishs**: 15 条鱼 {FishImage, Name, Description, Rarity(1/2/3), maxWeight, minWeight}
- **Rarity**: 1 普通(Score500,decay3)/2 稀有(1000,8)/3 珍贵(1500,12)
- **Const 常用**: [1]珍稀系数0.85 [2]进度上限200 [3]完美窗1s [4]提杆窗5s [5/6]咬钩1.5~5s [7]溜鱼30s [8]长按40/秒 [9]点按12/次 [10/11]换向5~8s [12]单次得分上限60 [14]长按拉近倍率1.1 [15]长按震屏倍率0.2 [16]短按震屏倍率0.35 [17]短按震屏时长0.3 (14~17 为**倍率/秒**语义, 乘基准像素 SHAKE_BASE_AMP, 2026-09-04 接入) [19]完美加时5s [21]休整2s [22]排行显示50 [23]**鱼饵道具3381(在Value1字段)**——2026-09-01 废弃的只是"消耗鱼饵"玩法(改每日次数 playCnt)，**配置行一直存活且是假显示道具的正规出处**，勿再记成"行废弃"(2026-09-28 纠错)

## ⚠️ weight 单位口径 (2026-09-11 改 ×1000, 推翻 09-01 的 ×100)

**服务端 weight 协议字段是 ×1000 定点整数**（820 = 0.82kg；原 ×100 精度不够提了一位），Fishs 配置 maxWeight 是真实 kg。**四入口归一**：DataMgr.onSyncCollection ÷1000 / Settle.InitFunc 在 nil 早退**之后** ÷1000（失败分支 weight=nil，早退前除会崩）/ chatLibrary 分享卡 ÷1000（extraArgs.weight 由服务端组装消息时填，客户端只发 fishId）/ Book 总分不再算（totalScore 第三参直读，getFishScore 保留给单鱼评分）。不能改 pto 原表——多监听共享同一实例且 doHook 遍历顺序不定，原地除会随机除 1~2 次。⚠️ 改造前发出的历史分享消息(×100)在新客户端显示 1/10。验证锚点: Fishs[202]银刀鱼 maxWeight=4.0，打印 820 → ÷1000=0.82kg 合理、÷100=8.2kg 超 maxWeight 两倍必炸珍稀判定。

## DataMgr 架构 (2026-09-01 建)

`s9/panel/activity/act1105/Act1105DataMgr.lua`（全局 mgr, 注册三触点: s9/module/global.lua:770 + base globalMgr.lua TYPE"ACT_1105_DATA"/TYPE_CONF, lazy 需重启生效）:
- **协议缓存**: `_collectTbl`(图鉴, weight已归一) / `_playCnt`(剩余次数); `reqData()` 拉图鉴+fish_info 两协议; 不自动拉(限时活动, 主面板/Book InitFunc 调)
- **NEW/新发现三态存档**(SAVE_DATA "act1105_book", key `<userId>_view`): seen=图鉴点开看过(NEW=已解锁&&not seen, 点击详情才清, 仅已解锁可markSeen) / known=已知解锁(结算"新发现"判重) / based=首次基线标记(不能靠存档非空判断, 防 onSettled 抢先写档)
- **结算支持**: `getRecord`/`isNewUnlock`(带 _collectTbl~=nil guard)/`isRareFish`/`onSettled`(known并入+缓存weight取max防重复标突破, 不维护count)
- 回调第一参是 mgr 实例; 同协议与面板/红点多监听追加式并存
- **Task**: 每日任务（Target 纯数字，AutoClaim；**RewardPlayTime**=送钓鱼次数字段，服务端按它发次数不发道具，客户端用它假显示鱼饵3381，见 2026-09-07 会话）；**BookTask**: 图鉴进度奖（Target 小数 0.2~1.0，渲染×100；同样有 RewardPlayTime 字段，假显示未做）
- **Rank**: 区间制 {MaxRank, Reward}——1/2/3/10/50/100/300，查表取"最小 ≥rank 的 MaxRank"档

## 核心公式

- 钓鱼评分 = ⌊Rarity.Score × (1 + weight / Fishs.maxWeight)⌋（D196，客户端算）
- 图鉴总分 = Σ已解锁鱼的最优评分；图鉴进度% = 已解锁数/总数
- 珍稀个体 = weight ≥ maxWeight × Const[1](0.85)（客户端算，>=/>口径曾在需求待确认）

## 玩法状态机（Game.lua）

GameState 控制器[抛竿前,抛竿后,上鱼时,溜鱼] + _state 0~4；四方向纯计时（FISH_DIRS，鱼跑向 vs 按对侧按钮）；spine **e50014** 唯一表现层（皮前缀 hei/jin 按 isRare，片段 idle/paogan/{皮}_shanggou 基底/{皮}_{zuo,you}dian 点按轻|chang 长按重/shougan 收杆，**载体=FGUI 预置 Graph `lineGraph`**（ComScene 组成员），2026-09-04 由自建 graph 迁入）；QTE 三环缩圈(ringOuter/ringShrink/ringPerfect，**完美中心固定锚在"环缩到按钮边框重合"时刻 ≈2.03s**（2026-09-04 定稿，优于需求 D92-93 随机口径：视觉对齐即时机）；完美=Const[3]±0.5s 容差，奖励 Const[19]+5s)；进度条 n54.fishSlider(GSlider 禁交互)。

## 震屏/镜头拉近 方案A + GoWrapper 坐标链 (2026-09-04)

> ⚠️ 本节的"快照锚点/每次刷新写 pivot+xy"做法已被 **2026-09-22 屏幕适配终版**取代（见下节）；GoWrapper 坐标链、GGroup 特性、力竭/结算修复仍有效。

**方案A**：震动走 ComScene 组 `setXY`（GGroup.SetXY→MoveChildren 级联成员，增量平移）；缩放走组员各自 `setScale`，成员 pivot 预归一画面中心（`(640-x)/w` 统一公式，全屏矩形恰 0.5/0.5，超界安全无 clamp）→ setScale 不动 xy，与组级震动正交。组员 2026-09-04 时={n21,n71,n70,n67,lineGraph}，**2026-09 背景视频版后={bgLoader,n67,lineGraph}**（三张静态图 n21/n71/n70 设不可见移出、视频载体 bgLoader 入组，另增 onAdaptScreenSize→refreshSceneFxAnchors+applySpinePos 屏幕适配联动）。**GGroup 不是容器**（成员仍挂父容器靠 group 引用关联，不能 AddChild）、**无 scale 级联**（对组 setScale 静默无效）——这是选方案A的根因。FGUI 相机(StageCamera)全 UI 共用，动它=全 UI 抖+hitTest 错位，不可用。

**spine 落点公式**：`落点 = 载体GObject(xy) + (xoffset, −yoffset)`（y 在 DisplayObject.SetPosition `v.y=-yv` 翻转）。lineGraph 被设到 (640,360)+SPINE_POS={0,-280} → (640,640)。**GoWrapper 的 pivot 补偿失效**（SetWrapTarget 里 SetSize(0,0)→contentRect 0×0），载体 setXY 是裸挪；但缩放锚点=gameObject 位置，载体设在画面中心则 zoom 自动围绕中心。spine 经 `SetNativeObject` **替换** graph 的 displayObject（非子物体挂载），渲染层级=载体 graph 的编辑器显示顺序。

**力竭/结算状态泄漏两修**（2026-09-04）：① updateShake 的 holding 判定补 `not f.exhausted`——力竭 2s 休整期 f.dir/warnT/_holdBtn 全保留，长按不松手会持续震屏缩放（轮询型守卫清单漏新状态，入口型 onReelTap/updateHoldScore 原本就有）；② gameOver 失败分支补 `playSpine("idle2", true)`——此前失败不切 spine，长按循环动画（SkeletonAnimation 自驱不依赖 updateFrame）在透明 notMaskTouch 结算窗下无限重播。详见 [act1105_fishing_2026-09-04_shake_zoom_spine_linegraph.md](../sessions/act1105_fishing_2026-09-04_shake_zoom_spine_linegraph.md)。

## 屏幕适配终版 + 视频背景黑边 (2026-09-22, s9 主/s1 已同步)

**分辨率策略**：<16:9 → 设计 1280×960；横屏 <4:3 再 MatchWidth → GRoot=1280×(更高)，华为X5(624×556,qcf11 可模拟)=1280×**1141**。面板 makeFullScreen 跟随 GRoot；onInit 在 New 内部（InitFunc 之前）就跑，组关联已动过成员坐标。

**视频黑边三层模型**：`bgLoader(FGUI框) → RT(创建时拷贝框尺寸) ← mp4按原生比例画进RT`。FGUI层黑边=框没盖住(cover消)；RT内部黑边=mp4比例≠框比例(只有框比例=片源比例能消，cover治不了；Login mp4 1280×720 vs RT 1620×960 → 残留~2.5%/边)。**Login 稳的原因**：loaderBg 命中基类 getImgBgList 名单→tryAdjustImgBgSize(固定pivot+cover+center 三步无状态绝对值)自动跑。

**终版职责表**：bgLoader=蹭基类名单(覆写getImgBgList)+updateShake写cover×zoom；lineGraph=代码每次钉面板中心(SCENE_FX_PIN_CENTER，保 applySpinePos 鱼竿公式前提与策划调参参照系)+init一次性pivot锁；n67=位置全归组关联+一次性pivot锁。refreshSceneFxAnchors 只管缩放+钉位，不写其他位置。

**两类"resize后失效"bug（帧循环常驻写入者+一次性捕获基准）**：①pivot增量公式漏加当前pivot→二次进入节点甩飞~pivot×尺寸(实测~950px)；②_shake.baseX 只捕获一次→resize后每帧把组拽回旧位置(打印正确但下帧被毁，底部210px黑边，重进才好)→onAdaptScreenSize 重置基准(扣lastOx/lastOy)。**写每帧写位置的逻辑必问"基准在resize后还有效吗"**。

**s1 鱼竿消失定案（配置问题）**：autocode/Spine.lua 表只到 50013 **无[50014]**(资源 e50014.b 在盘)，getPath(50014) nil.Path 报错被 initSpine pcall 吞→全赛季鱼竿无声消失(s9同挂)。修复=把 e50014 登记回 spine 配置表重导表。**pcall 吞错必须打 err**。调试打印三处(funclib/videoPlayer/s1initSpine)标 TODO 临时调试待清理。

详见 [act1105_fishing_2026-09-22_x5_adapt_video_bg_refactor.md](../sessions/act1105_fishing_2026-09-22_x5_adapt_video_bg_refactor.md)。

## 资源路径（extGLoader setUrl 直读 assets/res）

- 鱼立绘(结算): `assets/res/ui/act1105/fishs/%s.png` (FishImage)
- 鱼图鉴: `assets/res/ui/act1105/fishs/showpanel/%s.png`
- 渔场图: `assets/res/ui/act1105/fishery/%s.png` (FisheryImage)

## ⚠️ spine 封装同名短路 (2026-09-03, 全项目 spine 通用)

**`AnimationName` 属性 setter 有同名短路**（SkeletonAnimation.cs:112-128）：同名+同 loop 直接 return 不重播。**单次动画要重复播必须直调** `spineNode._animation.state:SetAnimation(0, name, false)`（程序化 API 不受影响，循环动画继续走属性法恰好利用短路防重设）。Act1105 playSpine 已分流实现（replaySpineOnce + pcall + fallback 预清缓存）。封装 setAnimation 的 trackIdx 形参没透传（固定 track0）；无时长查询/AddAnimation/完成回调，SPINE_DUR 常量是假定值。

## 玩法计时架构：暂停门模式 (2026-09-03)

timerHandler 无 pause API、createCountDownTimer 是服务器时钟差值驱动（挡不住时间流逝）→ **计时全面 dt 化**（5 类 timer 改 updateFrame 每帧 dt 递减字段）+ `updateFrame` 开头 `_paused` 标志位单点冻结（照 Act1070 LIB.update 模式）。暂停时手动 remove 未决 fallTimer/guardTimer（真实时间驱动的 onceTimer 不受门影响）；所有 touch 入口加 _paused 挡（MENU notMaskTouch 不遮底层）。次数消耗后移到抛竿：btnPaoGan 拦截 playCnt→s_start_fish→c_start_fish(isRare,playCnt) 回包驱动 startBite(true)，btnChoose/btnRegame 纯本地开面板。详见 [act1105_fishing_2026-09-03_pause_playcnt_tips_spine_fixes.md](../sessions/act1105_fishing_2026-09-03_pause_playcnt_tips_spine_fixes.md)。

## 红点方案（2026-09-01 已实施）

**actId=132**（Activity 表 [132] 行 ActType=1105，服务端已接 c_sync_act_red_point 推送）。落地：RP_ACT_1105 子模块（监听 c_req_fish_task_info / c_req_collection_info 算 `_hasTaskRp`/`_hasBookRp`）+ CHILD_CONF[132] 注册 + Act1105DataMgr.reqData() 统一拉两协议 + 主面板/FisherySelect 按钮红点（updateRedPoint）。判定口径与 Task 窗口 rewardState、Book 窗口 bAchieved 逐字一致。外层页签/HUD 由服务端主路+客户端兜底 OR。完整四步法与模板见 [project_redpoint.md](project_redpoint.md)。

## 任务面板假鱼饵显示 + GList 布局机制 (2026-09-07)

**假显示模式**：Task 面板 taskItemRenderer 里 Reward 循环后，`RewardPlayTime > 0` 时临时构造 `{reward_type=ITEM, item_type=3381, item_count=playTime}` 传 createRewardItem（与真奖励同链，不污染共享配表）。3381 硬编码（Const[23] 已废弃）。**GList 布局坑（源码级，GList.cs UpdateBounds）**：
- rewardList 视口 345×109 恰好装 3 个 106px 图标（Common/Item d8vw7s）
- 原配置「横排流动+水平滚动」：流式按视口宽换行（GList.cs:2695 `curX+child.width>viewWidth`）→ 第4个掉第二行（垂直溢出），水平滚动滚不到 → 完全消失。**本质=溢出方向与滚动方向错配**
- 策划改「单行横排」（永不换行）后第4个戳出行右边缘可见一部分，完整显示需 UI 拉宽列表 ≥460+左移
- 诊断法：临时 `rewardList:setWidth(465)` 看图标是否冒出，验证后删
- ⚠️ fgui_hierarchy 的 exporter 会递归展开组件实例，URL 出现次数 ≠ 引用数；ComRankReward(v7rfk) 只被 Task 的 ComListReward(v7rfj) 用，钓鱼 Rank 用的是 ComListRank(v7rfg)→ComRankInfo(v7rfh)，互不影响
- ⚠️ act1105 面板在 s1/s3/s5/s6/s7/s8/s9/s1001 有 8 份拷贝，改哪份看登录服务器加载的赛季目录

## 图鉴分享到聊天 (2026-09-07 已实施, 全链路)

Book 详情 ComFishInfo **n62**【分享】→ CHAT_SHARE 选频道 → 聊天卡片 ComAct1105FishShare(Chat包) → 点卡片弹 ACT_1105_FISH_SHARE(Act1105包 FishShare 壳+n23 ComFishShare 内卡)。事件号 SHARE_FISH=72、协议 s_share_fish.pto 均已备；**五注册点全接**（chatMsgSendArgs clsShareFish / chatMessage shareMsgTbl / chatLibrary 渲染器+LATEST_SHARED_MSG / Conf 注册 / Book n62 接线）。联调口径：extendStr={fishId,weight×1000,isRare,count}（服务端打包，2026-09-11 精度从×100提为×1000），**score 客户端自算**（与 getFishScore 同式），serverName 取 srvId→extendStr→自己服名。⚠ 弹窗 Conf 不配 notBlur（配了整屏黑，notBlur 会 opaque 藏掉底下所有界面）。完整接入清单见 [project_chat_share.md](project_chat_share.md)。

## 背景视频链路 (2026-09-16, 仅 s1)

**s1 独有新实现；s3~s9/s1001 是死代码**（Act1105Game.lua 用不存在的枚举 key `ACT1105_FISHERY_BG` 无后缀 → videoId=nil → 整链静默 no-op，且无预载代码；回流需 `initFisheryVideo`+`preloadFisheryVideos` 两段一起同步）。

- **槽位枚举**: `ACT1105_FISHERY_BG_1/2/3`（videoLibrary VIDEO 枚举表尾，槽位号=渔场列表序），路径 `video/act1105/%s.mp4`（1001/1002/1003 已落地 StreamingAssets）
- **预载三件套**（"活 RT"方案，目的达成）: Fishery `preloadFisheryVideos` 预载今天开放渔场（≤3 实例 prepare + 预绑 1600×960 RT 幕后渲染）→ prepare 完成事件 hook 里静音循环**预播**保温 RT → Game `bindAndPlay` `setTexture` 直贴有画面 RT 同帧上屏；已 prepared 不重 load（重设 url 重启 prepare）。跨天 `refreshOnDayChange` 会重预载
- **生命周期**: 实例跟 Fishery 面板（其 ReleaseFunc 销毁三槽位）；**Game 刻意不写 ReleaseFunc**——原注释：pause 会在循环回绕点留下无帧 RT，重进偶发黑屏，故全程持续播绝不 pause/stop（三路解码常开换零黑帧）。⚠️ MGR 层 onEnterBackground 仍会自动 pause 全部视频（切后台变量排查时要排除）
- **进 Game 偶发短黑屏根因 = FGUI 新面板首帧整面板材质空窗口**（不是视频问题；spine 走 3D 链不受影响故"鱼竿在背景黑"）。静态底图 n21/n71/n70 已被设不可见（SCENE_FX_MEMBERS 相应只剩 bgLoader/n67/lineGraph）使窗口直接见底。源码链与 Debug.Break 定案法见 [project_fgui_render_material.md](project_fgui_render_material.md)
- **NTexture 缓存**: 预载建 RT 时同步 `video._nTexture = FairyGUI.NTexture(video._rTexture)`，Game 取 `video._nTexture or 现场新建`——省进面板重帧一次构造+GC；共享安全性论证（GLoader.Dispose 不销毁 setTexture 纹理 / NTexture 无引用计数）见 fgui_render_material
- 视频日志开关: videoLibrary.lua:1 `bShowLog = true`（Create/Prepare/Play Finish/Remove；注意 OnVideoFinish 挂 loopPointReached，循环视频每圈都打）

## 按钮特效体系：单实例 vs 多实例 (2026-09-18)

**Act1105 三类按钮特效**：HOLD 长按 12418(1.5s，按钮内部 effectPoint，addEffectGo 单实例+边沿触发 _holdActive，松手 clearBtnEffects 即清) / TAP 点按 12419(0.3s) / LA_GAN 拉杆 12421(0.9s)——后两者走 **addEffectGoMulti 多实例**（每发新建子 Graph+新实例，LastSec 自杀，连点不打断、同锚点互不顶掉），锚点 = UI 包 **ComBtnEffect 组件**（btnEffectRight/btnEffectLeft 实例，原为裸 Graph 后转组件）。⚠️ **锚点必须是 Component**（addEffectGoMulti 内部 addChild→addNativeChild 仅 clsGComponent 实现，Graph 走基类 assert）；反之锚点转 Component 后 addEffectGo（替换 displayObject）不可用。**UI 命名反转**：btnLeft 在屏幕右侧，TAP_EFF_NODE={btnLeft="btnEffectRight", btnRight="btnEffectLeft"}。特效 GO 场景挂载链：UI 面板树→锚点 Container→"GoWrapper" GO→prefab 实例（GoWrapper.cs:97 SetParent），面板销毁整树销毁不泄漏，遮挡由 FGUI renderingOrder 决定。Effect 表 12419/12421 无 Sound 配置（multi 不播音效零损失）。详见 [act1105_fishing_2026-09-18_bitecap_tapeff_multieff.md](../sessions/act1105_fishing_2026-09-18_bitecap_tapeff_multieff.md)。

## ⚠️ 未决 _spineFallTimer 跨状态存活 + 点按得分夹紧 (2026-09-18)

① playSpine 单次+fallback 的回落 onceTimer 是"未决回调"，**所有状态跳转函数都要清**（pauseGame/onBite/力竭分支/restart 四处已清，全赛季同步）——漏清的后果：快咬(1.5~2.0s,≈14%)时陈旧回落把上钩 shanggou 顶成 idle，玩法状态机不受影响所以"后面一切正常"。② 点按/长按得分路径必须同款 `math.min(增量, MOVE_SCORE_CAP - dirScore)` 夹紧+gain≤0 早退——点按曾裸加，原配置 12/60 整除永不触发，Const[9] 调大后一发越限且 addProgress 全额进真实进度（双倍分 bug）。

## 弱网两连修：结算次数直显 + 退出补结算 (2026-09-18, s1 主改/s9 同构)

- **次数直显**：DataMgr 监听 c_start_fish 回包本地扣 `_playCnt`（回包=服务端扣款成功的确认，拒绝/超时不扣不错扣）；Settle 首屏直显缓存删每局 reqData；**btnChoose(返回渔场) 补刷渔场 n287 + reqData**——FULL_SCREEN 开 GAME 时渔场只是 hideAll 隐藏、关 GAME 恢复显示**不重走 InitFunc**（[fullScreenPanel.lua:85-141](../../../../../Assets/StreamingAssets/script/base/module/fairyGUI/panel/fullScreenPanel.lua)），次数和红点都不会自动刷；且连钓循环(Regame→Game→Settle)中无人拉 fish_info，不补拉则"连钓N局回渔场任务红点不亮"
- **红点时序原则**：红点数据住红点模块(全局)，显示靠 OnActRedPointChange hook 广播——隐藏的面板监听仍存活、恢复显示即见最新态；"可见时刻"必须有拉取覆盖(进面板InitFunc/返回渔场/退出垂钓/开Task/Book)
- **退出补结算**：`_casting=true`(已发 s_start_fish 未回包)期间 `_state` 仍为 0，btnExit 只查 `_state~=0` 漏掉窗口→服务端已扣次数开局却等不到结算→玩家卡死。修法 `or _casting`；TCP 同连接保证先 start 后 settle；迟到 c_start_fish 因 GAME 已销毁监听注销而无害。残留：guardTimer 3s 清 _casting 后延迟回包窗口退出仍不补，依赖服务端按局幂等(联调项)
- ⚠️ 同协议监听者 doHook pairs 遍历顺序无保证——面板直连协议读 DataMgr 缓存有竞态，要么 hook 通知里取要么时序确定点显式读

## PC 端适配：键盘 + ESC 链路 + HelpDes (2026-09-08~09, 仅 s1)

- **键盘轮询**：OnKeyboard hook 只有 anyKeyDown **没有抬起事件**，长按无法收尾→updateFrame 轮询 `UnityEngine.Input.GetKeyDown/GetKeyUp`（ClientCmdDebuger 先例）；GetKeyDown=触摸Begin(设_holdBtn)/GetKeyUp=触摸End+onReelTap，与手指同链；空格=状态主按钮(state0→onPaoGanTap/state2→onLaGanTap，两方法从 getBtnConf 提取共用)。**UI 命名反转**：btnLeft 在屏幕右侧(xy=1093)、btnRight 在左侧(xy=49)——键位按玩家直觉反接(A/←→btnRight)，与特效段 TAP_EFF_NODE 同源坑
- **ESC 链路**：keyBoard.cs OnGUI KeyUp(Escape)→globalOnQuitButtonPress→PHONE_BACK.backFunc→normalBackFunc 取 backPanelList 栈顶→**面板有 _quitFunc 走之否则 tryClose 裸关**(绕过一切业务逻辑，是漏结算根因)。终态：GAME._quitFunc=弹 ACT_1105_MENU，退出收敛到 MENU.btnExit 单点；MENU._quitFunc=close+resumeGamePanel
- **HelpDes 帮助按钮系统**(零代码接规则弹窗)：面板基类 base.lua:111 tryRegisterHelpBtn(普通)/subComPanel.lua:143(SUB_COM)→DATA_HELP_DES.getHelpDesInfo(**packName+comName**) 查 autocode/HelpDes→UI_FUNCLIB.registerHelpBtn(uifunclib.lua:2224) 绑 BtnName 声明的按钮。点击：配 IntroID→INTRODUCTION 图文页；只有 Title+Des→RULES(=Rule包.ComRule)；BtnName 支持路径{"labelTitlePanel","btnWenhao"}。**覆盖关系：getBtnConf 先绑、HelpDes 后绑且同用 setTouchUpFunc→HelpDes 覆盖面板绑定**，进表的按钮面板不要再绑。Act1070 的 btnRule 无代码绑定就是这个机制(HelpDes[129])
- **中文控制器名结论**：全链 UTF-8 安全(.lua 字面量与 .bytes 内名字)、branch 只译文本不动结构名、外服无编码问题；失败模式=getController nil→当场崩(开发期暴露非线上静默)。s1 Fishery 的"渔场状态"已改英文 fisheryType(全项目唯一中文标识符先例已消除)

## 面板功能补全批次 (2026-09-09~16, 仅 s1)

- **排行截止倒计时**：Act1105.lua 的 updatePanel(actLeftSec,bestWeight,rank) 是**死代码**(actLeftSec 全项目无调用方，面板恒显"排行已截止")→删，改 updateRankCountdown 本地自算：`ACT_LIB.getActStartTime(actId)+Const[20].Value1(590400s≈结束前4小时)−服务器时间`，归零回调切已截止；格式 ConvertSecondToDHMS("%s天%02d:%02d:%02d"，多天倒计时项目标准，不足1天自动退化HMS)。⚠️ Const[20] 在 **Value1** 字段(Game 的 getConst 读 Value2 不能复用)；FGUI 文案 13465/15552 本就按排行结算设计
- **图鉴默认选中**：默认值必须在 setItemsNum(触发itemRenderer)**之前**定(否则渲染时 nil 无黄框，且点击早退 `==id then return` 使"再点第一条也没框")；优先级=第一个NEW角标鱼(已解锁&&没看过,与isNew同口径)→第一个已解锁→第一个；数组序=视觉序；`list:scrollToView(idx-1)` 滚动可见(0起,arena同款)
- **Task 前往分流**：Task[1]钓鱼5次 TaskKind=1/[2~4]活跃度 TaskKind=2；kind2→clearPanel+MAIN_TASK日常页(SkipWindow获取途径惯例:先关后开,反序会把新面板也关掉)；kind1→关窗+渔场未开则开(两入口覆盖,同n95)。jumpBtn gear=Disp:rewardState[未达成] 自动显隐
- **渔场未开放拦截**：btnChoose/n11 点击 `TELLME_BASE.normalById(38912)`，用渲染时算的 isOpen 闭包(与"渔场状态"控制器同源,显示锁的必拦)
- DataMgr 新增(用户实施,s1/s9同构)：_castSvrTime/isCrossDaySinceCast(抛竿回包时刻+跨天判定)、armEndTimer/onActEnd(活动到点自动关7面板+ACTIVITY+飘字38970)、_totalScore缓存+getTotalScore

## 音效接入 (2026-09-18, 仅 s1，其他赛季拷贝未同步)

- **规格源**：`autocode/Sound.lua` 10547~10568，每条 Comment=触发时机（10554 策划标注忽略）。Wwise 事件名驱动，详见 [project_sound_wwise.md](project_sound_wwise.md)
- **三渔场环境音**：10566赤壁/10567汉水/10568锦江，Game InitFunc 按 `_curFisheryId` 查表三选一，进 Game 播/退 Game 停（原单条 10548 弃用）
- **辅助三件套**：playFishSound/stopFishAudio(key)/stopFishLoopSounds；循环句柄 `_ambAudio/_bendAudio/_holdAudio`，Game ReleaseFunc 只停音效不碰视频（视频防黑帧不 pause 的约束不受影响）
- **按压音矩阵（挂 setTouchBeginFunc + 键盘 GetKeyDown，不挂 onReelTap——按错在那里 early return）**：点按方向摁对且可得分→10557；长按方向按下长按钮→无声(10561承担)；其余按压→10556。"可得分"=非力竭+warnT过+分未满，与得分函数 guard 同口径（修掉力竭期间播10557：力竭时 f.dir 保留旧方向是坑源）
- **10559 发力**=每方向段首次有效点按（`f.faliPlayed` 标记，pickFishDir 重置）；**10562 长按结束**=仅力竭打断播，主动松手无声；10558 弯折循环=onBite 起播、gameOver/暂停停、恢复 state2/3 续播
- 完整挂点表/决策过程/矩阵：[act1105_fishing_2026-09-18_sound_effects.md](../sessions/act1105_fishing_2026-09-18_sound_effects.md)

## 相关会话

- [act1105_fishing_2026-08-25_s9_full_flow.md](../sessions/act1105_fishing_2026-08-25_s9_full_flow.md) — 全流程接入主记录（页面/协议/决策/坑）
- [act1105_fishing_2026-09-01_datamgr_marks_playcnt.md](../sessions/act1105_fishing_2026-09-01_datamgr_marks_playcnt.md) — DataMgr体系从零建 + 图鉴NEW/结算三标记 + weight×100归一 + 鱼饵改每日次数协议改名 + getPanel查不到SUB_COM/天数自然日两个根因修复 + 按钮互换/ComMenu渔场鱼列表
- [redpoint_2026-09-01_act1105_full_chain.md](../sessions/redpoint_2026-09-01_act1105_full_chain.md) — 红点全链路实施（四步法/服务端主路实验/口径决策/DataMgr 统一请求）
- [act1105_fishing_2026-09-03_pause_playcnt_tips_spine_fixes.md](../sessions/act1105_fishing_2026-09-03_pause_playcnt_tips_spine_fixes.md) — 暂停门(计时dt化)+消耗后移抛竿+btnTips转发交互+spine同名短路顿挫根治
- [act1105_fishing_2026-09-04_shake_zoom_spine_linegraph.md](../sessions/act1105_fishing_2026-09-04_shake_zoom_spine_linegraph.md) — 震屏/拉近方案A(GGroup级联+成员中心pivot)+spine迁lineGraph+GoWrapper坐标链排障+力竭/结算状态泄漏修复+完美窗口口径定稿
- [act1105_fishing_2026-09-18_bitecap_tapeff_multieff.md](../sessions/act1105_fishing_2026-09-18_bitecap_tapeff_multieff.md) — 上钩被打断(onBite清未决fallTimer)+点按得分夹紧+点按/拉杆特效addEffectGoMulti多实例(ComBtnEffect锚点/单多实例选型表/GoWrapper挂载链/UI命名反转)
- [act1105_fishing_2026-09-07_fake_bait_glist_layout.md](../sessions/act1105_fishing_2026-09-07_fake_bait_glist_layout.md) — Task面板假鱼饵3381×RewardPlayTime + GList显示不出根因(流式换行×水平滚动方向错配)+setWidth诊断法+fgui_hierarchy实例展开坑
- [chat_share_2026-09-07_act1105_fish_share_full_chain.md](../sessions/chat_share_2026-09-07_act1105_fish_share_full_chain.md) — 图鉴分享到聊天全链路实施（主记录在 chat_share 模块，双索引）
- [act1105_fishing_2026-09-16_video_bg_blackscreen_material_window.md](../sessions/act1105_fishing_2026-09-16_video_bg_blackscreen_material_window.md) — 背景视频链路全景(预载/预播/复用RT·仅s1·旧赛季死代码) + 进Game偶发黑屏根因(FGUI首帧材质空窗口,Debug.Break定案) + NTexture缓存
- [act1105_fishing_2026-09-18_s1_pc_weaknet_batch.md](../sessions/act1105_fishing_2026-09-18_s1_pc_weaknet_batch.md) — 弱网两连修(次数直显+btnExit or _casting补结算) + PC键盘(轮询映射/空格/ESC链路_quitFunc) + 面板补全(排行截止倒计时Const[20].Value1/图鉴默认选中NEW+scrollToView/Task跳转TaskKind分流/×1000四入口/总分服务端直读) + HelpDes帮助按钮机制 + 中文控制器名结论
- [act1105_fishing_2026-09-18_sound_effects.md](../sessions/act1105_fishing_2026-09-18_sound_effects.md) — 钓鱼19条音效接入(Sound表Comment驱动)：三渔场amb/按压音矩阵(摁对同得分口径/长按不播)/每方向首按发力/力竭才播长按结束/循环句柄三件套+ReleaseFunc兜底(仅s1)
- [act1105_fishing_2026-09-22_x5_adapt_video_bg_refactor.md](../sessions/act1105_fishing_2026-09-22_x5_adapt_video_bg_refactor.md) — 华为X5适配终版(黑边三层模型/bgLoader蹭tryAdjustImgBgSize名单/lineGraph钉中心保策划调参)+两类resize失效bug(pivot再入/shake基准stale)+s1鱼竿消失=autocode Spine表漏50014
