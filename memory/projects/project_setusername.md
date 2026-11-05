# 起名/改名 SetUserName (s1~s9, s1001 通用)

> 玩家首次起名（内城新手引导末尾）+ 后续改名（金币/首次免费）。面板注册名 SET_USER_NAME / SET_USER_NAME_NB，同用 Preguide 包 PlayerName 组件。

## 核心文件
| 角色 | 路径（s{N} 为当前赛季目录） |
|---|---|
| 通用面板 | s{N}/panel/SetUserName.lua（SET_USER_NAME，InitFunc(freeRename)） |
| 新手起名面板 | s{N}/panel/SetUserNameNewbie.lua（SET_USER_NAME_NB，继承前者，guide=0） |
| 面板注册 | s{N}/panel/Conf.lua（packName=Preguide, comName=PlayerName, notMaskTouch=true） |
| FGUI 组件 | Preguide 包 PlayerName（.claude/fgui_hierarchy/Preguide.md） |
| 触发链 | base/module/enterGame/base.lua INNER_NEWBIE 节点（:611~655） |
| 引导流程 | s{N}/module/innerNbGuide/guide/flow.lua（主流程 :1337 OPEN_PANEL SET_USER_NAME_NB） |
| 引导管理器 | s{N}/module/innerNbGuide/mgr.lua（playGuide/tryPlayGuide/checkAndTryPlayGuide） |
| 断点存档 | s{N}/module/innerNbGuide/innerNbGuideLibrary.lua（ACCOUNT_LOCAL_DATA "innb"/"step"） |
| 随机名 | base/module/randomName.lua（RANDOM_NAME.genRandomName） |
| 协议 | for_caller.s_set_user_name(name, isFirst, gender) / c_set_user_name(ret) |

## PlayerName 控制器
- `guide`[新手,普通,免费,隐藏]：0 新手（btnConfirmed + 性别选择）、1 普通（btnConfirmed2 金币改名）、2 免费（btnFree 首次免费）。SetUserNameNewbie 设 0；SetUserName 按 InitFunc(freeRename) 设 2 或 1。
- `sex`[男,女,无]：仅 guide=新手 显示 male/female 选择。
- `arae`[大陆,台服,韩国,东南亚]：InitFunc 按 isRastarProxy/isUserjoyProxy/isRastarKoreaProxy/isRastarSeaAllProxy 设置。btnRandomName 仅 大陆/台服 显示；东南亚按字节计数验长度且 txtTips 换文案 38875。

## 触发机制（首进起名）
- c_req_login_info(innbTag, lynbTag, birthTag) → innbTag 未完成 + GAME_CONFIG.PRE_NEWBIE_TAG_2 开 → 内城新手引导末尾 OPEN_PANEL SET_USER_NAME_NB → WAIT_EVENT "INNBG_SET_USER_NAME"。
- 新手成功回调：doHook(OnInnerNewbieEvent, "INNBG_SET_USER_NAME") 放行引导 + RASTAR_SDK.onTutorialFinish()。整体 override 基类（无 TELLME 提示）。非 isRastarAsianProxy 才预填当前用户名。
- 引导完成：onProcessFinished 发 s_finish_inner_nb() 通知服务器。客户端只有"标记完成"方向，重置已完成账号需服务端。
- 本地断点续跑：存档点 flow.lua store=2/3/4（store=4 在起名前），重登按 "innb"/"step" 进恢复 gid 再接回主流程。

## 内服测试方法
1. **新账号全流程**：全新账号（innbTag 未完成）+ PRE_NEWBIE_TAG_2 开。
2. **直接开面板**：调试通道执行 `PANEL.create(nil, "SET_USER_NAME_NB")`；`PANEL.create(nil, "SET_USER_NAME", true)` = 免费改名态（第 3 参透传 InitFunc）。
3. **伪造断点**：`INNBG_LIB.saveLocalData("step", 1323)` 后重登 → 恢复流程接回主流程，只剩闭幕+起名（需 innbTag 未完成）。

## PRE_NEWBIE_TAG_2 开关
- GM 面板 qcf11 "打开内城前置"（base/module/debug/qcf11.lua:355，开/关）
- 登录面板 n50 连点 5 次（base/panel/login/Login.lua:727，切换）
- 选服界面 touchPreNewbieTest 连击（base/panel/login/ChooseServer.lua:309，只关不开）

## 相关会话
- [setusername_2026-10-08_nb_guide_trigger_research.md](../sessions/setusername_2026-10-08_nb_guide_trigger_research.md) — 触发链全景 + 校验规则 + 内服三方案（纯研究）
