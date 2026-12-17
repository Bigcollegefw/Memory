---
project: act1138
description: 特技道具抽取活动：面板体系/配置表/协议族/actId=171/累抽奖励链路/本地红点模式/奖励展示两轨制
---

# Act1138 特技道具抽取 (活动存在于 s4~s10；cum 累抽协议仅 s10)

## 基本信息
- **actType=1138，actId=171**（Activity 表 [171] 行；红点框架/活动通用接口用 actId）
- FGUI 包 `a1138ui0`，层级文件 .claude/fgui_hierarchy/Act1138.md
- 面板族（s10/panel/Conf.lua 475-479）：
  | PANEL 名 | 组件 | lua |
  |---|---|---|
  | ACT_1138 | Act1138 `main01` | panel/activity/Act1138.lua |
  | ACT_1138_REWARD | RewardPreview `prev01` | Act1138Reward.lua |
  | ACT_1138_BUYITEM | BuyItem `buy001` | Act1138BuyItem.lua |
  | ACT_1138_SHOP | Store `shop01` | Act1138Shop.lua |
  | ACT_1138_TIMES_REWARD | TimesReward `timespop` (2026-11-10 新增) | Act1138TimesReward.lua |

## 配置表 autocode/ActReward/Act1138.lua
| Sheet | 内容 | 函数 |
|---|---|---|
| Const | [1]抽卡消耗道具 3429 / [2]每券翠玉价 200 | getValueByKey |
| CumulativeReward | 4 档累抽(Count=100/200/300/400，Reward 为**单个** reward 结构 3430×200) | getCumulativeRewardConf / getCumulativeRewardInfo(idx) |
| Reward | 抽卡奖池(RewardID/Rate/RewardNum/ShowRate) | GetAllRewardList |
| Store | 兑换商店(goodsId→Price/Reward/UnLock) | GetAllStoreList / getStoreInfo |

## 协议族 s10/common/protocol/activity/exclusive_draw/
| 协议 | 参数 | 用途 |
|---|---|---|
| s/c_req_exclusive_draw | req(count) / resp(ret, rewardList) | 抽卡（回包**无 drawCnt**，累抽数要重拉 cum_info） |
| s/c_req_exclusive_draw_state | - / resp(ret, stateList) | 商店关注列表（btnShop 红点数据） |
| s/c_set_exclusive_draw_focus | - / resp(ret, focusList) | 设关注 |
| s/c_buy_exclusive_draw_ticket | | 购买抽卡券 |
| s/c_exchange_exclusive_draw_goods | | 商店兑换 |
| s/c_req_cum_info | - / resp(drawCnt, gotList) | 累抽信息 |
| s/c_get_cum_reward | req(rewardIdx) / resp(rewardIdx, ret) | 领累抽奖励（不弹奖，服务端通用渠道下发） |

## 红点（面板本地版，2026-11-10 定案不接框架）
- btnTimesReward 红点（2026-11-11 修复版）：`setControllerIndex("HasReward", isRed and 1 or 0)` + `UI_FUNCLIB.updateRedPoint(getWidgetChild("btnTimesReward", "comRedPoint"), isRed)` **两行缺一不可**——comRedPoint 是 0x0 空锚点(红点靠 updateRedPoint 动态挂，1108 同款)，但锚点被 gear=Disp:HasReward 控制，"无"态隐藏锚点会连累红点。UI 的 HasReward 控制器属多余(1108 无控制器纯锚点)，下次改包删掉后可简化为单行
- 判定：任一档 `not got[idx] and drawCnt >= Count`（与弹窗列表"可领取"口径逐字一致）
- 数据流：开面板/抽卡后 s_req_cum_info → 面板存 _drawCnt/_cumGotTbl；领奖 c_get_cum_reward 标记已领
- 是否接 RP 框架的判断标准见 project_redpoint.md「接框架 vs 面板本地的判断标准」

## 奖励展示两轨制（跨活动通用结论）
- 抽卡类（动画时序+定制结算）→ 业务回包自带 rewardList 客户端自弹（本项目用 {dontMerge=true}）
- 发放类（鉴定/登录/许愿）→ 服务端推 c_show_reward 全局弹（RewardPanel.lua for_maker 注册；**引导期运行时丢弃**、参数表达力弱）
- 抽卡回包无 drawCnt 时，累抽数变化靠重拉 s_req_cum_info（勿本地累加）

## 抽卡表现（同事 2026-11-11 加，s5 首发后同步 s5~s10）
- btnSkip 跳过动画**持久化**：SAVE_DATA 存档 key `act1138_skip`/`{userId}_autoSkip`，InitFunc 读回 _isSkip
- `_isSkip=true` 抽卡回包直接 showRewardList；否则 playRaffleAnim（STOP_TIMER 0.3s 轮播 comGoods1/2 的 effNode 特效 12445，结束播 effect 节点(n75_guvw) 12444 后弹奖励）；`_isRaffling` 防连点；ReleaseFunc 清特效与 timer
- ⚠️ c_req_exclusive_draw 回包里 s_req_cum_info 重拉必须在 `_isSkip` return 分支**之前**（否则跳动画抽法不刷累抽红点，曾出 bug 已修）

## 累抽弹窗 TimesReward(`timespop`) 结构要点
- 列表 `listReward`（GList，item=ComTimesReward `timesrow`）；弹窗 ctrl `state`[未全部完成,已全部达成]（控制底部 groupNum=txtTitle+txtNum 累计抽数）
- 列表项 ctrl `state`[可领取,不可领取,已领取]：0 可领(btnReceive 发 s_get_cum_reward)/1 未达/2 已领(imgReceive 图标)
- btnReceive 被 gear=Disp:state[可领取] 隐藏，非可领态无需绑空回调
- 配置 Reward 是单个结构 → `UI_FUNCLIB.createRewardItem(info.Reward)` + addItem（TimesRwd 的 RewardTbl 是数组，两处写法不同）
- ⚠️ GList 渲染正确序列：`removeItemsToPool()` → 循环内 `addItemFromPool()`（自带添加）+ setItemInfo，**勿再 addItem**——TimesRwd 模板自带的 `listRwd:addItem(item)` 是历史冗余（#117574 审查，2026-11-11 已修 s5~s10）

## 相关会话
- [act1138_2026-11-10_cum_reward_full_chain.md](../sessions/act1138_2026-11-10_cum_reward_full_chain.md) — 累抽奖励全链路 + 红点接框架→回退定案 + season_merge.py 修复
