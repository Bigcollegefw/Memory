---
project: setusername
date: 2026-10-08
seasons: s1~s9, s1001 通用
description: 起名/改名触发链全景梳理 + 内服跑起名功能三方案（纯研究，无代码改动）
related_projects:
  - project_born
  - project_ui_panel_pattern
  - project_channel_region
---

# 起名/改名 SetUserName (s1~s9, s1001 通用) - 触发链全景与内服测试方案

## 本次任务
查"内服（开发测试服）怎么跑出玩家第一次进游戏起角色名的流程"。纯研究，未改任何代码。
（起名面板在所有赛季同名存在、结构一致，触发链在 base/ 共享，判定全赛季通用；行号以 s1 为准，其余赛季同构可能有 ±5 行偏移，如 s3/s1001 的 OPEN_PANEL 在 1337、s2~s9 在 1332。）

## 改动文件
无（纯研究）。

## 完整触发链（外服首进起名的真实链路）
```
登录 → s_req_login_info
  → c_req_login_info(innbTag, lynbTag, birthTag)         base/module/enterGame/base.lua:490
  → INNER_NEWBIE 节点                                     base/module/enterGame/base.lua:611
     ├─ innbTag == NEWBIE_FINISH → 直接进城（老账号）        :632
     └─ innbTag 未完成 且 GAME_CONFIG.PRE_NEWBIE_TAG_2 开  :636
          → INNBGUIDE_MGR tryPlayGuide()                  :648
          → 内城新手引导主流程（战斗/剧情/对话，gid=1）
          → OPEN_PANEL "SET_USER_NAME_NB"                  s1/module/innerNbGuide/guide/flow.lua:1337
          → WAIT_EVENT "INNBG_SET_USER_NAME"（起名成功放行） :1338
```
- 能否起名由**服务器 innbTag** 决定——内服看不到起名的根本原因：内服账号引导均已完成。
- PRE_NEWBIE_TAG_2 关闭时走 :651 `s_finish_inner_nb()` 直接进城（跳过整个内城引导）。
- 恢复流程 gid=5（flow.lua:1741~1744）也有一份 OPEN_PANEL SET_USER_NAME_NB + WAIT_EVENT，是断点续跑的接回点。

## 关键事实
### 面板两层
| 面板注册名 | 文件 | 说明 |
|---|---|---|
| SET_USER_NAME_NB | s{N}/panel/SetUserNameNewbie.lua | 新手起名态，继承 PANEL_SET_USER_NAME，initPanel 强制 guide=0 |
| SET_USER_NAME | s{N}/panel/SetUserName.lua | 通用面板，InitFunc(freeRename) 决定 guide=2(免费)/1(普通) |
- 两者同用 Preguide 包 PlayerName 组件（.claude/fgui_hierarchy/Preguide.md）。
- PlayerName 控制器：`guide`[新手,普通,免费,隐藏]、`sex`[男,女,无]、`arae`[大陆,台服,韩国,东南亚]。
- male/female 头像与性别选择仅 guide=新手 显示；btnClose 仅 普通/免费 显示；btnRandomName 仅 arae=大陆/台服 显示（东南亚/韩国无随机名按钮）。

### 协议
- 确定按钮 → `for_caller.s_set_user_name(name, isFirst, gender)` → 服务器回 `c_set_user_name(ret)` → 成功关面板（SetUserName.lua:10 注册监听）。
- 新手态 btnConfirmed 传 isFirst=true（SetUserName.lua:114，同时带性别选择）；普通/免费改名传 false。
- 引导整体完成时 onProcessFinished 发 `s_finish_inner_nb()`（mgr.lua:112）。客户端只有"标记完成"方向，**重置方向在服务端**（无客户端协议可重置已完成账号）。

### 校验规则（SetUserName.lua validName，:72~97）
- 长度：Const 2531(最小) / 2530(最大，3281 可按 accountType 覆盖)，按 getUtf8WorldCount 字符数。
- isRastarSeaAllProxy（东南亚）改按 getUtf8ByteCount 字节数，且 txtTips 换文案 38875。
- isContainEscapeChar 拒绝转义字符。
- 随机名：RANDOM_NAME.genRandomName()（base/module/randomName.lua）。
- 普通改名花费：Const 2539[MONEY_TYPE.GOLD]，扣费前 checkGoldEnoughAndSupply。

### 新手态成功回调（SetUserNameNewbie.lua:12~16）
- RASTAR_SDK.getSdkObj():onTutorialFinish()（SDK 埋点：完成教程）
- doHook(OnRoleNameChanged, newName, "")
- doHook(OnInnerNewbieEvent, "INNBG_SET_USER_NAME") ← 引导 WAIT_EVENT 监听的就是这个事件
- 注意它整体 override 了基类 onSetUserNameSuccess（基类的 TELLME 提示不会走）。
- initPanel：非 isRastarAsianProxy 才预填当前用户名（亚洲代理渠道起名框留空）。

### 引导断点续跑（本地存档）
- 进度存 ACCOUNT_LOCAL_DATA，路径 `"innb"`，键 `"step"`（innerNbGuideLibrary.lua:630~648，getRecordProgress/recordStep，仅 gid=1 主流程记录）。
- 主流程存档点三处：flow.lua:237 store=2、:577 store=3、:1323 store=4。store=4 在起名面板前约 14 步（闭幕对话之前）。
- 重登 playGuide（mgr.lua:132~144）→ getStepInfoByRecord（flow.lua:1783）按本地进度映射进恢复 gid（2/3/4），恢复流程末尾 tryRunProcess(rtgid, rtstep) 接回主流程。

## 内服跑起名三方案
### 方案A：新账号全流程（最真实）
全新账号（innbTag 天然未完成）+ 确认 PRE_NEWBIE_TAG_2 开。缺点：完整引导流程很长。

### 方案B：调试通道直接开面板（最快，只测面板本身）
任意可执行 Lua 的调试入口（qc TCP 通道 qcinit.lua:1404 的 loadstring；GM 面板 qcf11）执行：
```lua
PANEL.create(nil, "SET_USER_NAME_NB")    -- 新手起名态（带性别选择）
PANEL.create(nil, "SET_USER_NAME")       -- 付费改名态 guide=1
PANEL.create(nil, "SET_USER_NAME", true) -- 免费改名态 guide=2
```
PANEL.create 第 3 参起透传给面板 InitFunc（同 ACCOUNT_LOGIN 传账密的模式，Login.lua:117 有实例）。

### 方案C：伪造断点重登跳到起名前（折中）
```lua
INNBG_LIB.saveLocalData("step", 1323)
```
重新登录 → 引导从恢复流程 gid=4（flow.lua:1614）接回主流程 → 只剩闭幕对话 + 起名。
前提：账号 innbTag 未完成。已完成账号重登直接进城，根本不进引导分支。

## PRE_NEWBIE_TAG_2 开关位置（三处）
| 位置 | 行为 |
|---|---|
| GM 面板 qcf11 "打开内城前置" | base/module/debug/qcf11.lua:355 开/关切换 |
| 登录面板 n50 区域连点 5 次 | base/panel/login/Login.lua:727 切换（"preguide enabled/disabled"） |
| 选服界面 touchPreNewbieTest 多点连击 | base/panel/login/ChooseServer.lua:309 **只关不开** |

## 注意事项
- 已完成引导的账号客户端无法自行重置（只有 s_finish_inner_nb 标记完成方向），需服务端同事 GM 指令重置新手引导标记。
- 方案B 直接开 SET_USER_NAME_NB 点确定会真发 s_set_user_name(name, true, gender)，老账号上服务端如何处理未验证（可能拒绝也可能成功）。
- 起名引导链属于"内城新手引导 innerNbGuide"，与"洛阳前置 lynbGuide"（PRE_NEWBIE_TAG_1）是两套；改名面板不在任何引导里，平时由改铭/设置类入口打开（本次未查，需要时搜 `PANEL.create.*"SET_USER_NAME"` 的带参调用）。

## 关联文件
| 角色 | 路径 |
|---|---|
| 通用面板 | Assets/StreamingAssets/script/s1/panel/SetUserName.lua |
| 新手面板 | Assets/StreamingAssets/script/s1/panel/SetUserNameNewbie.lua |
| 面板注册 | Assets/StreamingAssets/script/s1/panel/Conf.lua:606~607 |
| 触发链 | Assets/StreamingAssets/script/base/module/enterGame/base.lua:611~655 |
| 引导流程 | Assets/StreamingAssets/script/s1/module/innerNbGuide/guide/flow.lua |
| 引导管理器 | Assets/StreamingAssets/script/s1/module/innerNbGuide/mgr.lua |
| 断点存档 | Assets/StreamingAssets/script/s1/module/innerNbGuide/innerNbGuideLibrary.lua:629~649 |
| 随机名 | Assets/StreamingAssets/script/base/module/randomName.lua |
