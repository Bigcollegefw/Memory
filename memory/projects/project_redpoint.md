---
project: redpoint
description: 红点系统两层框架：RP_ACTIVITY(服务端协议管页签/HUD) + RP_ACT_xxx(活动数据协议管子界面按钮) + 通用四步接入法
---

# 红点系统 RedPoint (s1~s9 + s1001 通用)

> 2026-09-01 建立，源自 Act1105 红点全链路实施（见相关会话）。

## 目录结构 (module/redpoint/)

| 文件 | 模块名 | 职责 |
|---|---|---|
| modules/base.lua | RED_POINT_MODULE | clsRpModule / clsActRpModule / clsGiftRpModule 基类 |
| modules/activity/activity.lua | RP_ACTIVITY | 活动根红点：`_rpTbl[actId]` + `CHILD_CONF` 子模块映射 |
| modules/activity/actXXXX.lua | RP_ACT_XXXX | 各活动红点子模块（27+ 个） |
| redpointLibrary.lua | RED_POINT_LIB | `getActRpModuleByActId` 等查询入口 |
| redpointMgr.lua | RED_POINT_MGR | 根管理，`showData(true)` 调试总入口 |

## 两层结构

**外层 RP_ACTIVITY（数据 100% 来自服务端）**
- `_rpTbl[actId]` 只由 `c_req_act_red_point` 回包 / `c_sync_act_red_point` 推送写入，值 = NEW / YES / NO 枚举
- NEW 优先级最高，首次点开经 `s_set_act_view_time` 消耗；部分附属活动 NO_NEW_RP_ACT 过滤
- 管辖：**活动界面左侧页签 + 主界面 MainRightUp 活动入口**（两处 UI 零代码，均已监听 OnAllActRedPointChange）
- 判定 `checkHasActRp`：先 `ACT_LIB.checkHasRpByRpState(rpState)`（≠NO 即亮）→ 服务端说 NO 时才回落问子模块 `checkHasRp()`
- 刷新点位：切内外城(PostSceneObjCreate) / 关活动面板(onPanelReleaseAfter) → `refreshAllActRp` → `s_req_act_red_point`；**不保证跨天实时性**

**内层 RP_ACT_xxx（活动自己的数据协议）**
- clsActRpModule 子类监听活动数据协议自己算，变化后 `doHook(OnActRedPointChange, actId)`
- 父模块收到 → 重算 `_rpTbl[actId]`（NEW 时不覆盖）→ `OnAllActRedPointChange` → 页签/HUD
- 数据"打开活动才会请求"，收到后反向更新一次大红点

**Hook 链**：`OnActRedPointChange`(单活动，活动子界面听这个) → `OnAllActRedPointChange`(全部，入口 HUD 听这个)

## 接框架 vs 面板本地的判断标准（2026-11-10 Act1138 讨论定案）

判断依据是**红点状态的消费范围**，不是红点逻辑的简单/复杂：

- **面板本地算**（项目主流，30+ 面板）：红点只在本面板一个按钮显示、数据开面板即拉。例：Act1138 btnTimesReward/btnShop、TimesRwd 全家(act1027/1028/1086/1108)。UI 预埋 comRedPoint+控制器的直接 setControllerIndex，没预埋的用 updateRedPoint 动态挂
- **接框架建 RP_ACT_xxx**：红点要**穿出面板**——反推入口大红点 / 多面板共享同一判定 / 服务端没管入口红点需要客户端兜底。例：Act1105 三连穿透+主面板/渔场双面板共享；act1136 只有 checkHasRp 根红点无按钮级（纯入口客户端参与）
- Act1138 教训：服务端已接入口红点 + 单按钮消费 + 开面板即拉数据三条全命中前者，接了框架又回退（改 4 文件收回到面板内 20 行）

## 四步接入法（新活动接红点）

1. **新建子模块** `modules/activity/actXXXX.lua`：继承 clsActRpModule；init 存状态 + regEvents 监听数据协议；算完 `HOOK.doHook(HOOK.HookType.OnActRedPointChange, self:getActId())`；`checkHasRp()` 根红点 + `checkHasXxxRp()` 按钮级细粒度
2. **注册两处**：global.lua 加 `RP_ACT_XXXX`（lazy=true，按活动号排序插入）+ activity.lua `CHILD_CONF[actId]`
3. **数据请求**：按"数据变化边界"发包（打开面板 / 结算返回路径）；最佳实践 = 统一进活动 DataMgr 的 `reqData()`——回包多播，请求与存储解耦，Mgr 不必消费它请求的数据
4. **按钮 UI**：面板 InitFunc 注册 `OnActRedPointChange`（过滤 actId）+ `updateRp()` 用 `UI_FUNCLIB.updateRedPoint(widget, bool)`；打开时先刷一次
   - 守卫写法：`rpModule and rpModule.checkHasXxx and rpModule:checkHasXxx() or false`（CHILD_CONF 未注册时 getOrCreateActModule 返回默认基类实例，无自定义方法，直接调用 nil 报错）

**服务端配合**：接入现有 `c_sync_act_red_point` 推送（actId 状态，奖励可领变化推 YES/NO），**无需新协议**；需核对推送 actId 与 Activity 表行 key 一致。

## 调试
- `RED_POINT_MGR.getInst():showData(true)` — 全量红点状态（rpTbl + childMTbl 各活动子模块）
- `RED_POINT_LIB.getActRpModuleByActId(actId)` — 取单活动子模块（不存在会按 CHILD_CONF 创建）
- **验证服务端链路最快法**：临时注释 CHILD_CONF + global.lua 注册 → 页签/HUD 仍亮 = 服务端推 YES 正常（外层红点不依赖客户端子模块）

## 踩坑
- **actId ≠ actType**：CHILD_CONF 键 = Activity 表行 key；查 `autocode/Activity.lua` 按ActType 反查（例：1105 → actId 132）
- `UI_FUNCLIB.updateRedPoint(com, bCreate, offset, rpType, params)`（uifunclib.lua:2184，createRedPoint:2129）：代码动态创建 Common/ComPointTips **addChild 挂进目标控件内部**，**FGUI 无需预埋红点节点**；默认挂右上角，控件内有 `red_point_position` 子节点则用其坐标；RP_TYPE.NUM + params.showNum 显示数字角标
- **红点是挂进锚点内部的子节点——锚点被 gear=Disp 隐藏时红点连带不可见**（Act1138 实例：comRedPoint 0x0 空锚点+HasReward 控制器 gear，初版只切控制器红点永不显示）。遇"空锚点+控制器 gear"的 UI：代码同步切控制器+updateRedPoint 双行最鲁棒（兼容 gear 单页/全显两种配置），或让 UI 把 gear 改全显后单行即可
- **判定口径必须与窗口显示逻辑逐字一致**（含取整方式）——保证"按钮亮 ⇔ 窗口内该奖励显示可领取"，两种口径会造成同屏矛盾
- 协议回包多播：面板 / DataMgr / 红点模块可同时监听同一协议，互不影响
- 任务类红点通用判定：`isFinish==1 && isGot==0`（字段名按各活动协议）

## 相关会话
- [redpoint_2026-09-01_act1105_full_chain.md](../sessions/redpoint_2026-09-01_act1105_full_chain.md) — Act1105 全链路实施，四步法首发验证（含服务端主路实验、口径决策、按钮三件套模板）
- [act1138_2026-11-10_cum_reward_full_chain.md](../sessions/act1138_2026-11-10_cum_reward_full_chain.md) — 接框架后评估回退本地版，定案「接框架vs本地」消费范围判断标准（含 act1136 只有根红点、30+ 面板本地主流的证据链）
