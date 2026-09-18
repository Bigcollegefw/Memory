---
project: act1105_fishing
date: 2026-09-18
seasons: s1 主改; s9 由用户自行同步(两季代码已同构: ×1000/totalScore/playCnt本地扣/结束关面板)
description: 弱网两连修(结算次数直显+退出补结算) + PC键盘操作(AD方向键/空格/ESC链路) + 面板功能补全批次(排行截止倒计时/图鉴默认选中/任务跳转分流/weight×1000/总分服务端直读) + HelpDes帮助按钮系统研究
related_projects:
  - project_act1105_fishing
  - project_fgui_package
---

# 钓鱼 Act1105 (s1 主改) - 弱网批次 + PC 适配 + 面板功能补全 (2026-09-06~09-18)

## 本次任务
跨多日批次：①弱网下结算页次数延迟 → 抛竿回包本地扣减直显；②弱网退出漏结算 → btnExit 补 settle(0)；③PC 键盘 A/D/←/→ 长短按 + 空格抛竿/拉杆 + ESC 退出链路；④主面板排行截止倒计时(替代死代码 updatePanel)；⑤图鉴默认选中第一个 NEW 鱼+滚动可见；⑥Task 前往按钮 TaskKind 分流；⑦weight 精度 ×100→×1000 + 图鉴总分服务端直读；⑧HelpDes 帮助按钮系统机制研究。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | s1/panel/activity/act1105/Act1105DataMgr.lua | c_start_fish 回包本地扣 _playCnt(弱网次数直显底座) + weight÷1000 + 缓存 totalScore(第三参)+getTotalScore |
| 改 | s1/panel/activity/act1105/Act1105Settle.lua | 删每局 reqData+监听→直显已扣缓存; weight÷1000 |
| 改 | s1/panel/activity/act1105/Act1105Menu.lua | btnExit 条件 `_state ~= 0 or _casting`(弱网退出必补 settle) |
| 改 | s1/panel/activity/act1105/Act1105Game.lua | KEY_BTN_MAP+updateKeyboard 轮询; 空格=状态主按钮; onPaoGanTap/onLaGanTap 提取共用; _quitFunc |
| 改 | s1/panel/activity/act1105/Act1105.lua | updatePanel(死代码)删除→updateRankCountdown 本地自算; ConvertSecondToDHMS 天数倒计时 |
| 改 | s1/panel/activity/act1105/Act1105Book.lua | 默认选中 getDefaultSelFishId(NEW→已解锁→第一个)+scrollSelIntoView; bookScore 改服务端 totalScore |
| 改 | s1/panel/activity/act1105/Act1105Task.lua | jumpBtn 按 TaskKind 分流(2=活跃度跳日常页/else=关窗去渔场) |
| 改 | s1/panel/activity/act1105/Act1105Fishery.lua | btnChoose 未开放拦截飘字 38912; 控制器中文"渔场状态"→英文 fisheryType(用户改) |
| 改 | s1/panel/chat/chatLibrary.lua | 分享卡 weight ÷1000(服务端组装消息的定点数) |

## 关键决策

### 1. 弱网次数直显: 回包确认即本地扣减, 不在按键时扣
- **选了**: DataMgr 监听 c_start_fish 回包时 `_playCnt-1`（回包=服务端扣款成功的确认信号）; Settle 首屏直显缓存
- **原因**: 按下抛竿时扣则拒绝/超时会错扣; 回包驱动永不错
- **没选**: 面板各自监听 c_start_fish 刷 UI——同协议监听者 doHook pairs 遍历顺序无保证(读的可能是未扣值), 且 numYuer 是 gear=Disp:GameState[抛竿前] 回包后立即隐藏, 刷了看不见

### 2. btnChoose(返回渔场) 保留 reqData 的原因
- 连钓循环(Regame→Game→Settle)中无人拉 fish_info → 任务红点数据滞后; 实测推演"连钓5局回渔场红点不亮"成立 → 返回渔场时刻补拉(此时玩家已脱离结算页, 回包慢只影响红点点亮速度, 次数已本地直显)
- Task/Book/主面板/Fishery 的 InitFunc 与 Menu.btnExit 均有拉取, 唯一漏的就是这条恢复显示路径

### 3. FULL_SCREEN 面板开新面板 = 隐藏不销毁
- [fullScreenPanel.lua:85-116](../../../../../Assets/StreamingAssets/script/base/module/fairyGUI/panel/fullScreenPanel.lua) hideAll/restoreHide: 开 GAME 时渔场只是 setHiddenByFullScreen, btnChoose 关 GAME 时**恢复显示旧实例不重走 InitFunc** → 次数/红点不会自动刷新, 需手动补刷(渔场 n287 用已扣缓存, 红点用 reqData 回包驱动)
- 隐藏期间 registerHookEvent 监听仍存活, hook 广播照达(只是看不见), 恢复显示即见最新状态

### 4. PC 键盘: 轮询而非 OnKeyboard hook
- **选了**: updateFrame 每帧 `UnityEngine.Input.GetKeyDown/GetKeyUp`(照 ClientCmdDebuger 先例)
- **原因**: globalOnKeyBoard 只在 anyKeyDown 触发**没有抬起事件**, 长按松手无法收尾; GetKeyDown=触摸Begin(设_holdBtn), GetKeyUp=触摸End+onTouchUp(onReelTap), 与手指完全同链
- **坑**: 控件名与屏幕位置相反——btnLeft 在屏幕右侧(xy=1093)/btnRight 在左侧(xy=49), 键位映射按玩家直觉反接(A/←→btnRight), 已在 KEY_BTN_MAP 注释标 ⚠️
- 空格=状态主按钮: state0→onPaoGanTap / state2→onLaGanTap(两方法从 getBtnConf 提取共用, guard 全套共享)

### 5. ESC 链路与 _quitFunc
- 链路: keyBoard.cs OnGUI KeyUp(Escape) → globalOnQuitButtonPress → PHONE_BACK.backFunc → normalBackFunc 取 backPanelList 栈顶 → **面板有 _quitFunc 走之, 否则 tryClose 直接关**
- 漏结算根因: ESC 走 tryClose 绕过一切业务逻辑; 修法=三个面板挂 _quitFunc 照各自按钮口径
- **最终形态(用户改)**: GAME._quitFunc = 弹 ACT_1105_MENU —— 所有退出统一收敛到 MENU.btnExit 单点(比散在三个 _quitFunc 更优); MENU._quitFunc=close+resumeGamePanel(防 GAME 卡 paused)

### 6. 弱网退出补结算: `or _casting`
- 根因: `_casting=true`(已发 s_start_fish)到 c_start_fish 回包之间 `_state` 仍为 0, btnExit 只查 `_state ~= 0` 漏掉窗口 → 服务端已扣次数开局却等不到结算, 玩家卡死
- 修法一行: `gamePanel._state ~= 0 or gamePanel._casting`; TCP 同连接保证服务端先 start 后 settle; 迟到的 c_start_fish 因 GAME 已销毁监听注销而无害(DataMgr 全局监听照常扣次数, reqData 权威值校准)

### 7. 排行截止倒计时: updatePanel 是死代码
- `actLeftSec` 全项目无调用方, 主面板一直停 initPanel 的 showEnding=1; FGUI 文案本来就按排行结算设计(13465"排行截止倒计时："/15552"排行已截止")
- 改本地自算: `ACT_LIB.getActStartTime(actId) + Const[20].Value1(590400s≈6天20小时, 即7天活动结束前4小时) - 当前服务器时间`; 归零回调切已截止; 格式 ConvertSecondToDHMS("%s天%02d:%02d:%02d", 项目标准多天倒计时, 不足1天自动退化HMS)
- ⚠️ Const[20] 在 **Value1** 字段, Game.lua 的 getConst 读 Value2 不能复用

### 8. weight ×1000 精度改造(2026-09-11, 推翻 09-01 的 ×100 口径)
- 服务端定点 ×100→×1000, 四入口同步: DataMgr.onSyncCollection ÷1000 / Settle.InitFunc ÷1000(nil 早退之后) / chatLibrary 分享卡 ÷1000 / Book 总分不再算
- **分享卡隐藏入口**: 分享消息客户端只发 fishId, extraArgs.weight 由**服务端组装消息时填**(同一定点体系), 不同步则分享显示 1/10 重量
- totalScore: c_req_collection_info 第三参直读(DataMgr 缓存+getTotalScore), Book 删逐鱼求和; getFishScore 保留(单鱼评分仍客户端算)

### 9. 图鉴默认选中优先级 + 时序
- 时序坑: 默认选中必须在 setItemsNum(触发 itemRenderer) **之前**定值, 否则渲染时 _curSelFishId 还是 nil 第一条无黄框; 且点击早退 `== info.id then return` 导致"再点第一条也没框"
- 优先级: 第一个 NEW 角标鱼(已解锁&&没看过, 与 isNew 角标同口径) → 第一个已解锁 → 第一个; 列表数组序=视觉序(从左往右从上往下)
- 滚动: `self._listFish:scrollToView(idx - 1)`(0 起, arena/weapon 同款, 虚拟列表原生支持)

### 10. Task 前往按钮 TaskKind 分流
- 配置: Task[1]钓鱼5次 TaskKind=1 / Task[2~4]活跃度30/90/150 TaskKind=2
- kind2→clearPanel+MAIN_TASK 日常页(SkipWindow 获取途径同款惯例: 先关后开, 顺序反了会把新面板也关掉); kind1→关窗+渔场未开则开(覆盖渔场/主面板两个入口, 同 n95 前往垂钓)
- FGUI: jumpBtn gear=Disp:rewardState[未达成] 自动显隐, 与 n81 领取/n84 已领取三层互斥

### 11. HelpDes 帮助按钮系统(纯研究, 零代码接规则弹窗)
- 链路: 面板基类 base.lua:111 tryRegisterHelpBtn(普通面板)/subComPanel.lua:143(SUB_COM) → DATA_HELP_DES.getHelpDesInfo(**packName+comName**) 查 autocode/HelpDes 配置 → UI_FUNCLIB.registerHelpBtn 绑 BtnName 声明的按钮
- 点击: 配了 IntroID→PANEL.create INTRODUCTION 图文页; 只有 Title+Des→PANEL.create RULES(=Rule包.ComRule); SeasonIntroID 按赛季
- **覆盖关系**: getBtnConf 先绑, HelpDes 后绑且同用 setTouchUpFunc → HelpDes 覆盖面板绑定; 进表的按钮面板不要再绑
- Act1105 主面板 btnRule 空壳点击无反应的原因: HelpDes 表还没有 Act1105 的行; 策划加一行即通

### 12. 中文控制器名排查结论
- 全链 UTF-8(.lua 字面量→SLua→C# 与 .bytes 内名字同为 UTF-8), branch 分支只译文本不动结构名, 外服安全
- 失败模式: getController 找不到返回 nil → setControllerIndex 对 nil 赋值当场崩(开发期暴露, 不会线上静默)
- 全项目唯一中文标识符, 用户随后已改英文 fisheryType; 风险仅剩"另存为 GBK 编码"

## 可复用模式

### 弱网"回包确认即本地扣减"
```
发请求 → 服务端此刻扣 → 回包监听里本地缓存同步扣减 → UI 直显缓存
拒绝/超时不扣(回包不会来); 权威值由后续 reqData 回包自动校准(任务领奖送次数等场景)
```

### PC 键盘映射触摸语义
```
local KEY_BTN_MAP = { [KeyCode.A]="btnX", ... }   -- key→按钮名
updateKeyboard(): updateFrame 里轮询
  GetKeyDown → 触摸Begin 等价逻辑(设_holdBtn等)
  GetKeyUp   → 触摸End + onTouchUp 等价逻辑
瞬时按钮(无长按语义)直接 GetKeyDown 分发
```

### PHONE_BACK 自定义返回
`panel._quitFunc = function() ... end` 优先于 tryClose; PC ESC/手机返回键共用; 多面板退出逻辑可收敛到一个入口面板(如本例统一走 MENU.btnExit)

### 虚拟列表滚动定位
`list:scrollToView(idx - 1)`(Lua 1 基转 0 基), setItemsNum 之后直接调

## 注意事项
- **doHook 同协议监听顺序无保证**(pairs): 面板直连协议读 DataMgr 缓存型数据有竞态, 要么数据在 hook 通知里取(OnAct1105CollectionChange 模式), 要么在时序确定点显式读(btnChoose 补刷模式)
- numYuer gear=Disp:GameState[抛竿前]: Game 面板次数只在抛竿前可见
- guardTimer 3s 超时清 _casting 后、延迟回包未到时退出仍不补 settle——依赖服务端按局幂等(联调项)
- ×1000 改造前发出的历史分享消息(×100)在新客户端显示 1/10 重量(聊天记录不跨版本则无影响)
- TXT 宽度: txtactTime 按 HH:MM:SS 排宽, DHMS 格式更长需 UI 留宽
- 秒级倒计时给多天活动用 DHMS 别用 HMS(ConvertSecondToDHMS 内部 day==0 自动退化)

## 用户同期自行改动(记录现状, 未经本会话实施)
- Game._quitFunc 改为弹 ACT_1105_MENU(退出收敛单点)
- Settle n98 分享按钮 + shareFish(setFishId/setIsNew/setIsBreak, 胜利才显示)
- DataMgr(s1/s9 同构): _castSvrTime 记录抛竿回包时间 + isCrossDaySinceCast 跨天判定; armEndTimer/onActEnd 活动到点自动关 7 面板+ACTIVITY 聚合+飘字 38970; reqData 里挂 armEndTimer
- Game: SCENE_FX_COVER(bgLoader 满屏基准缩放)/refreshSceneFxAnchors/onAdaptScreenSize 自适应重锚点; c_req_fish_info 监听刷次数; armDayRefreshTimer
- Fishery: n11 未开放提示按钮; 控制器改 fisheryType

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s1/panel/activity/act1105/{Act1105DataMgr,Act1105Settle,Act1105Menu,Act1105Game,Act1105,Act1105Book,Act1105Task,Act1105Fishery}.lua |
| 聊天分享 | s1/panel/chat/chatLibrary.lua:2482-2508(shareMsgRenderer_fish) |
| 键盘链路 | Assets/csharp/engine/keyBoard.cs → base/module/globalFuncForEngine.lua(globalOnKeyBoard/globalOnQuitButtonPress) → base/module/phoneBack.lua |
| 面板基类 | base/module/fairyGUI/panel/base.lua:111(tryRegisterHelpBtn) / fullScreenPanel.lua:85-141(hideAll/restoreHide) / subComPanel.lua:143 |
| 帮助按钮 | base/module/uifunclib.lua:2224(registerHelpBtn) / autocode/HelpDes.lua / Conf.lua:548(RULES=Rule包.ComRule) |
| 时间格式 | base/module/funclib.lua:338(ConvertSecondToDHMS) |
| 配置 | autocode/ActReward/Act1105.lua(Const[20].Value1 排行结算590400s / Task TaskKind / Fishs maxWeight) |
