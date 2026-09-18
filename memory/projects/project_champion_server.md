---
project: champion_server
seasons: s5~s9 通用（数据表 ignoreSeasonExtend=true 全赛季共用）
description: 冠军服(耀世服)热力值评定页面 Act1093 — 数据表/面板/协议/FGUI 组件体系
---

# 冠军服 Act1093 (s5~s9 通用)

> 与 [[project_champion_auction]]（冠军拍卖）是 s8 冠军体系下**不同**的模块：冠军拍卖是跨服拍卖玩法，Act1093 是冠军服热力值排行榜 + 档位奖励评定页面。

## 概述
Act1093 是冠军服（耀世服）热力值评定页面：左侧本服热力值进度条 + 三档奖励（comRewardTier1~3），右侧其他服务器热力值排行（ListServer）。热力值达标的服务器晋升冠军服，解锁跨服拍卖等玩法。

## 核心文件

| 文件 | 角色 |
|------|------|
| `s{5~9}/panel/activity/Act1093.lua` | 主面板（5 赛季文件一致） |
| `s*/panel/activity/Act1093Reward.lua` | 奖励详情面板（读旧 Const[4/5/8/9]） |
| `autocode/ActReward/Act1093.lua` | 数据表：Const + Reward + TimeBegin 三表，ignoreSeasonExtend=true 全赛季共用 |
| `s*/module/uifunclib.lua` | setRewardItem/setComItemInfo（道具格渲染） |
| FGUI 包 | Act1093 (`r5rrk81t`)，层级见 `.claude/fgui_hierarchy/Act1093.md` |

## 数据表结构（autocode/ActReward/Act1093.lua）

三套表并存，新旧两条数据通路：

### Const 表
| constId | 含义 | 状态 |
|---------|------|------|
| 1/2/3 | 每日更新时间点/武勋系数/贡献系数 | Value1 标量 |
| 6 | 评定截止时间（开服第X天）=28 | Value1 |
| 7 | 达成门槛数值（万）=1000 | Value1 |
| 4/5/8/9 | 个人/问鼎/本服拍卖/跨服拍卖奖励（带 cross_server 字段） | **旧，标注废弃**，详情面板仍在用 |
| **10/11/12** | 三档客户端显示奖励（带 **ItemLabel** 字段控角标） | **新，主面板用** |

- ItemLabel 语义：`0不显示 / 1拍卖 / 2问鼎`，直接当 ComItem Type 控制器索引
- ItemLabel 双 l；注释里误写 ItemLable（单 l）

### Reward 表（按 tier 1/2/3 组织）
| tier | ScoreRequire | PersonalReward | AuctionReward | TopUnionReward |
|------|------|------|------|------|
| 1 | 400万 | — | ✓ | — |
| 2 | 700万 | ✓ | ✓ | — |
| 3 | 1000万 | ✓ | ✓ | ✓ |

- 主面板**只从这里取 ScoreRequire**（达成判断/阈值文本/进度条），奖励列表已改读 Const[10/11/12]
- 还含拍卖池字段：AuctionPool/AuctionFloor/AuctionNum/AuctionProbability（服务端拍卖用）

### 主要函数
| 函数 | 作用 |
|------|------|
| `getValueByKey(key)` | Const 表，返回 `Value1 or Value2 or Value3 or Value4` |
| `getRewardContent()` | 返回 Reward 表 Content（{[1],[2],[3]}） |
| `getThreshold()` | = Reward[3].ScoreRequire * 10000（最高档阈值） |
| `getPlayerRewardList(score)` / `getLeaderRewardList()` | 按达成度过滤的个人/问鼎奖励（注意用了 unpack，只取首元素） |
| `getAucPoolByLv(poolLv,...)` | 拍卖池概率（服务端用） |
| `getTimeBeginWindow(srvId)` | TimeBegin 表评定窗口 |

## 协议
| 方向 | 名 | 参数 |
|------|----|------|
| 发 | `for_caller.s_req_champion_score_rank()` | 无 |
| 收 | `c_req_champion_score_rank(list)` | 服务器热力值排行列表 |
| 发 | `for_caller.s_req_champion_server_score()` | 无 |
| 收 | `c_req_champion_server_score(score, isReachThreshold, countDown)` | 本服热力值/是否达门槛/倒计时秒 |

## FGUI 组件映射（Act1093 包 r5rrk81t）

| 组件 | 控制器 | 用途 |
|------|--------|------|
| 主面板 Act1093 | `Complete`/`Settlement` | 结算状态 |
| ComScoreMine | （重构后无控制器） | 本服热力值：comProScoreMine 进度条 + txtScoreNow 当前值。**注意：旧版有 IsComplete/txtScoreMax，新版已砍** |
| ComRewardTier（comRewardTier1~3 实例） | `IsComplete[未达成,已达成]` | 单档奖励块：comListItemTire1>listReward 奖励列表 + txtScoreT1 阈值 + n4 达成图标 |
| ComServer（ListServer 列表项） | `IsComplete[未达成,达成]` | 单服务器：txtServer/txtScript/progressScoreOther/txtScoreNow/txtScoreMax |
| ComItem（奖励格） | `Type[无标签,本服拍卖,联盟问鼎]` | 外层业务角标；内层 comItem 由 setComItemInfo 渲染 |

## 可复用模式（跨所有 panel 通用）

### getWidgetChild 多参数 = 逐层路径
- `a:getWidgetChild("X")` 只查直接子节点；`a:getWidgetChild("X","Y")` 逐层下钻
- 嵌套节点必须写全路径或分层取，否则返回 nil → `attempt to index (a nil value)`
- 详见 GComponent.lua:23 实现

### FGUI 道具格两套独立角标
- **业务角标**: 列表项外层 Type 控制器，`item:setControllerIndex("Type", x)` 设
- **属性角标**: 道具格自带（限时/新/品质Rank/兑换Exchange），`UI_FUNCLIB.setComItemInfo` 读 Item 表自动设，外层无法干预
- 调用链: setRewardItem → setRewardNormalItem → setComItemInfo
- 限时角标触发: `DATA_ITEM.isAdornItem(itemType)` 且 `getItemTime != ADORN_FOREVER_TIME` → Time 控制器=1（Item 表 Time>0，如 =30 天；=-2 永久）

### 数值单位换算
- 配置表 ScoreRequire 以"万"为单位（400=400万）
- 协议 score 是原始值（4000000），显示用 `formatScore = floor(score/10000).."万"`
- 达成判断要把"万"还原: `score >= ScoreRequire * 10000`

## 相关会话

- [champion_server_2026-08-11_reward_tier_ui.md](.claude/memory/sessions/champion_server_2026-08-11_reward_tier_ui.md) — 三档奖励改版（Const[10/11/12]+ItemLabel）+ comScoreMine 进度重构 + getWidgetChild 路径坑 + 限时角标来源
