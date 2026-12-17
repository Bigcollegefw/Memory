---
project: act1138
date: 2026-11-10
seasons: s5~s10（2026-11-11 用户经 season_merge 从 s10 全量同步，代码已 grep 验证六赛季一致；s4 无累抽功能——无弹窗文件/无 cum 协议注册，s2/s4 为弃用线）
description: Act1138 特技道具抽取补累抽奖励全链路：入口按钮+弹窗+协议+本地红点；红点接框架后评估回退定案"接框架vs本地"判断标准；附带 season_merge.py s+ 展开误含 s1001 修复
related_projects:
  - project_redpoint
  - project_activity
---

# Act1138 累抽奖励 (仅 s10) - 全链路实施 + 红点架构取舍定案

## 本次任务
Act1138（特技道具抽取，actId=171）补充累抽奖励：主面板 btnTimesReward 入口 → TimesReward 弹窗 → c_req_cum_info/c_get_cum_reward 协议对接 → 按钮红点。中途按钓鱼四步法接入红点框架，评估后回退面板本地版（定案判断标准）。附带修 season_merge.py 的 `s5+` 误含 s1001。

## 改动文件（最终态，回退后）
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | s10/panel/activity/Act1138.lua | InitFunc 加 s_req_cum_info；initPanel 绑 btnTimesReward→ACT_1138_TIMES_REWARD；regEvents 监听 c_req_cum_info/c_get_cum_reward 存 _drawCnt/_cumGotTbl；c_req_exclusive_draw 成功后重拉 s_req_cum_info；updateTimesRewardRed 本地算红点→setControllerIndex("HasReward") |
| 新建 | s10/panel/activity/Act1138TimesReward.lua | 累抽奖励弹窗（PANEL_WINDOW），照 actXuanji/TimesRwd 模式 |
| 改 | s10/panel/Conf.lua:479 | 注册 ACT_1138_TIMES_REWARD → packName=Act1138, comName=TimesReward |
| 改 | season_merge.py | maxNormalSeason 替代 maxSeason：`s(\d+)\+` 展开上限只算 season<1000，s1001 需显式写（2026-11 后他人新增规则：源是 s1 或目标展开含 s1 时自动把 s1001 加入目标，见 season_merge.py:64-66） |
| 同步 | s5~s9 同套文件 | 2026-11-11 用户 season_merge 从 s10 合入（含 4 个 cum 协议 pto + netpconf 注册） |
| 改 | s5~s10 六份 Act1138TimesReward.lua | 删 addItemFromPool 后的多余 addItem 行（#117574 审查） |
| 改 | s5~s10 六份 Act1138.lua | 红点补 updateRedPoint 双行（空锚点修复）；return bug 修复（s_req_cum_info 移到 _isSkip 分支前，跳动画抽法也刷红点）；同事先在 s5 加的 autoSkip 跳过动画持久化(SAVE_DATA 按 userId)+playRaffleAnim 抽卡动画(STOP_TIMER 轮播 comGoods effNode/特效 12444·12445/effect 节点 n75_guvw)随同步到位 |

## 关键决策

### 弹窗实现照 TimesRwd(actXuanji) 模板，两处刻意差异
- **选了**: 照 actXuanji/TimesRwd.lua 结构（PANEL_WINDOW + GList addItemFromPool + state 控制器三态 + btnReceive），但：
  1. 红点渲染：TimesRwd 用 UI_FUNCLIB.updateRedPoint(comRedPoint)；Act1138 的 comRedPoint 是 **0x0 空锚点** + `HasReward`[无,有] 控制器(gear=Disp)——初版只切控制器**红点根本不显示**（空锚点无可视内容，2026-11-11 排查确认）。最终：updateRedPoint 挂红点 + setControllerIndex 同步切，两行缺一不可（"无"态 gear 隐藏锚点会连累子级红点）
  2. btnReceive：TimesRwd 三态都显示（非可领绑空回调）；Act1138 的 btnReceive 被 gear=Disp:state[可领取] 隐藏，只绑可领态
- **原因**: UI 结构决定渲染方式；预埋控制器就用电控制器，updateRedPoint 是给无预埋场景动态挂的
- **没选**: 完全照抄 TimesRwd（红点机制和按钮显隐由 FGUI 结构决定，不能硬搬）

### 抽卡成功后重拉 s_req_cum_info 而非本地累加
- **选了**: c_req_exclusive_draw SUC 分支里重发 s_req_cum_info
- **原因**: 抽卡回包只有 rewardList 无 drawCnt（Act1027 能本地 `+findCnt` 是因为它回包带 findCnt）；服务端可能有保底/修正逻辑，累抽数以服务端为准
- **没选**: 本地 drawCnt + count

### 领取成功不弹奖励面板
- **选了**: c_get_cum_reward 只刷状态（用户与服务端确认：奖励由服务端通用渠道下发），照 TimesRwd 惯例

### 奖励展示两轨制结论（纯研究，跨活动通用）
- `c_show_reward`（common/protocol/user/）**存在**，desc="player login ok"，字段 normalReward/firstReward/splitTag，全局监听在 RewardPanel.lua:396 `for_maker.c_show_reward` 直接弹通用面板——但它 **isRunningGuide 运行时直接 return 丢弃**，且参数表达不了 dontMerge/十连标记
- **抽卡类（有动画时序+定制结算 UI）走业务回包自带 rewardList 客户端自弹**：Act1138({dontMerge=true})、Act1027(专用结算面板带 isMultiFind/isAcc)、Recruit 等全员如此——不是设计失误，是分工
- 发放类（鉴定/登录/许愿：ActWBoxIdentify/Gift1020Hero/WishDrop）走 c_show_reward

### 红点：接框架→回退本地版（本次最重要定案）
- **过程**: 先按钓鱼四步法接入（新建 RP_ACT_1138 + global.lua + CHILD_CONF[171] + 面板三件套消费），用户质疑"简单红点是否值得"后查证回退
- **证据**: ①面板本地 updateRedPoint 是项目绝对主流（30+ 面板，含 TimesRwd 全家/act1134/钓鱼面板自身也有本地部分）②act1136 接框架但只有 checkHasRp 根红点、无按钮级方法——它是给入口大红点做客户端参与的 ③钓鱼接框架是因为任务/图鉴三连穿透+主面板/渔场双面板共享判定
- **定案判断标准（按消费范围定，非简单/复杂）**: 红点只在本面板一个按钮显示+数据开面板即拉 → 本地；要穿出面板（反推入口大红点/多面板共享/服务端没管入口需客户端兜底）→ 接框架
- **Act1138 三条全命中本地**: 入口红点服务端已管、btnTimesReward 单消费点、开面板即拉数据
- 判断标准已同步写入 project_redpoint.md

### season_merge.py 的 s+ 语义修复
- 根因: initSeasonList 把 s1001 特意收进 seasonDirTbl 且 maxSeason=1001，`s5+` 展开成 range(5,1002) 误含 s1001
- 修法: 新增 maxNormalSeason（season<1000 才计入），`+` 展开只到它；s1001 仍在 seasonDirTbl，配置里显式写 `"s5+ s1001"` 即可带上
- 效果: `s10→s5+` = s5,s6,s7,s8,s9（s10 是源目录自剔、s2/s4 走 IGNORE_SEASON 剔）
- 顺带发现: 该脚本 svn list 命令行内嵌明文账号密码（不复述值）

## 可复用模式

### Act1138 面板本地红点（协议联动三件）
```lua
-- InitFunc: for_caller.s_req_cum_info() 拉数据
-- regEvents:
self:registerNetEvent("c_req_cum_info", function(self, drawCnt, gotList)
    self._drawCnt = drawCnt
    self._cumGotTbl = {}
    for _, rwdIdx in ipairs(gotList) do self._cumGotTbl[rwdIdx] = true end
    self:updateTimesRewardRed()
end)
self:registerNetEvent("c_get_cum_reward", function(self, rewardIdx, ret)
    if ret == COMMON_CONST.STATE.SUC and self._cumGotTbl then
        self._cumGotTbl[rewardIdx] = true
        self:updateTimesRewardRed()
    end
end)
-- updateTimesRewardRed: 任一档 未领 且 drawCnt>=Count → 两行缺一不可：
self:getWidgetChild("btnTimesReward"):setControllerIndex("HasReward", isRed and 1 or 0)
UI_FUNCLIB.updateRedPoint(self:getWidgetChild("btnTimesReward", "comRedPoint"), isRed)
-- comRedPoint 是 0x0 空锚点，红点靠 updateRedPoint 动态挂(uifunclib createRedPoint→addChild ComPointTips，1108 同款)；
-- 但锚点被 gear=Disp:HasReward 控制，"无"态隐藏锚点会连累挂入的红点，故须同步切控制器
```

### GList 渲染（2026-11-11 审查修正后）
```lua
listRwd:removeItemsToPool()
local item = listRwd:addItemFromPool()  -- 自带添加：内部 GetFromPool+AddChild，勿再 addItem
setItemInfo(self, item, idx, info, self._gotTbl[idx])
-- 不需要 listRwd:addItem(item)：addItemFromPool 已完成添加（GList.lua:54→GList.cs:349）
```

## 注意事项
- **红点不显示修复（2026-11-11，已同步 s5~s10 全量验证一致）**：初版只 setControllerIndex 红点永不显示——Act1138 的 comRedPoint 与 1108 同为 0x0 空锚点(红点全靠 updateRedPoint 动态挂)。同日 UI 更新版：btnTimesReward 移位到面板中心区、comRedPoint 的 gear 改为 `Disp:HasReward[无,有]`(两页全显锚点，控制器切换失效但双行代码鲁棒兼容两种 gear 配置)。同事同期在 s5 加了 autoSkip 跳过动画持久化(SAVE_DATA 按 userId 存)+playRaffleAnim 抽卡动画(STOP_TIMER 轮播 comGoods effNode/特效12444·12445/effect 节点)，其中 `_isSkip` 分支 return 曾绕过 s_req_cum_info 重拉(跳动画抽法不刷红点)——已修：重拉移到分支前，六赛季同步后 grep 验证行序一致
- **addItemFromPool 后勿再 addItem**（审查单 #117574 已修 s5~s10 六份）：`addItemFromPool` Lua 封装(base/module/node/fguiNode/GList.lua:54)→C# `GetFromPool+AddChild` 自带添加；再 `addItem` 走 `AddChildAt` 的 `parent==this` 分支=SetChildIndex 空操作，且 GList.AddChildAt override 会无条件重复 `onClick.Add(_itemClickDelegate)`（EventBridge.Add 先减后加去重故无双触发，纯浪费）。虚拟列表化后此写法会顺序错乱。**TimesRwd(actXuanji 全家 s1~s10+s1001) 模板自带此冗余行，抄它时未察觉——模板≠正确**
- **actId=171 ≠ actType=1138**（Activity 表 [171] 行 ActType=1138；若将来接红点框架 CHILD_CONF 键用 171）
- cum 协议（s_req_cum_info/c_req_cum_info/s_get_cum_reward/c_get_cum_reward）仅 s10 netpconf 注册，s4~s9 同步前需服务端+协议文件先行
- UI 重新导出后 .claude/fgui_hierarchy/Act1138.md 需重新导出才含新组件（本次 btnTimesReward/TimesReward/ComTimesReward 是用户导出新包后层级文件才查到的）
- 新建 lua 的 .meta 由 Unity 聚焦时生成，提交前确认（本次 Act1138TimesReward.lua）；删除 lua 时 meta 一起删（本次红点模块回退）
- 判定口径与弹窗显示逐字一致：`not got and drawCnt >= Count` ⇔ 列表项 state=0 可领取
- 主面板与弹窗各自监听同一批协议（registerNetEvent 广播），互不干扰天然解耦；弹窗领奖成功 → 主面板红点同步熄灭靠各自监听 c_get_cum_reward
- 本会话曾遇权限模式间歇拦截 Bash/编辑 .claude（luac/py_compile/记忆写入均被拦），代码校验以游戏热重载为准

## 关联文件
| 角色 | 路径 |
|------|------|
| 主面板 | s10/panel/activity/Act1138.lua |
| 累抽弹窗(新建) | s10/panel/activity/Act1138TimesReward.lua |
| 面板注册 | s10/panel/Conf.lua:475-479 |
| 配置表 | autocode/ActReward/Act1138.lua（CumulativeReward sheet + getCumulativeRewardConf/Info） |
| 协议目录 | s10/common/protocol/activity/exclusive_draw/（10 个 pto） |
| 参考模板 | s10/panel/activity/actXuanji/TimesRwd.lua（s1~s10 通用） |
| FGUI 层级 | .claude/fgui_hierarchy/Act1138.md（TimesReward `timespop` / ComTimesReward `timesrow` / btnTimesReward `HasReward` 控制器） |
| 工具脚本 | Assets/StreamingAssets/script/season_merge.py |
