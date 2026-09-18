---
project: champion_server
date: 2026-08-11
seasons: s5~s9 通用
description: Act1093 冠军服页面三档奖励改版（Const[10/11/12]+ItemLabel 角标）+ comScoreMine 热力值进度重构
related_projects:
  - project_champion_auction
  - project_fgui_package
  - project_item
---

# 冠军服 Act1093 (s5~s9 通用) - 三档奖励 UI 改版

## 本次任务
Act1093 冠军服热力值页面改版：移除旧奖励预览 comReward；comScoreMine 改为展示本服热力值进度条；新增三档奖励 comRewardTier1~3（进度条上三个位置），到档显示已达成；奖励角标（拍卖/问鼎）由 ComItem 的 Type 控制器控制。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `s5~s9/panel/activity/Act1093.lua` | 主面板改版（5 赛季文件一致）。删 initRewardPreview 系列；新增 updateRewardTiers；重写 updateSelfScore；setScoreCom 拆分只留 ComServer 用 |
| 美术改 | FGUI 包 Act1093 (`r5rrk81t`) | 移除 comReward；comScoreMine 重构（砍 IsComplete/txtScoreMax）；新增 comRewardTier1~3；ComItem Type 改为 `[无标签,本服拍卖,联盟问鼎]` |
| 策划配 | `autocode/ActReward/Act1093.lua` | Const 新增 [10][11][12]（客户端显示用奖励，带 ItemLabel 字段） |
| 未改 | `s*/panel/activity/Act1093Reward.lua` | 详情面板仍读旧 Const[4/5/8/9]，本次不动 |

## 关键决策

### 奖励数据源：Reward 表三字段 → Const[10/11/12]
- **选了**: 奖励列表从 `ACT_DATA.getValueByKey({10,11,12}[i])` 读，角标读 `rewardInfo.ItemLabel`
- **原因**: 策划新配了客户端显示专用表 Const[10/11/12]，每个 rewardInfo 带 `ItemLabel` 字段直接当 Type 控制器索引（0不显示/1拍卖/2问鼎），顺序和角标都策划在表里定，客户端不再按类型字段拼
- **没选**: 继续用 Reward 表的 PersonalReward/AuctionReward/TopUnionReward 三字段 + 硬编码角标（那是第一版方案，策划改表后作废）

### ScoreRequire 仍从 Reward 表读
- Const[10/11/12] 只有奖励数组、无阈值字段；达成判断、txtScore、进度条阈值仍走 `getRewardContent()`（Reward 表 [1]=400/[2]=700/[3]=1000 万）+ `getThreshold()`（=Reward[3].ScoreRequire*10000=最高档）

### comScoreMine 脱离 setScoreCom 独立渲染
- **原因**: 美术重构后 ComScoreMine 组件砍掉了 IsComplete 控制器和 txtScoreMax 节点。旧 setScoreCom 对它调 `setControllerIndex("IsComplete")`/`getWidgetChild("txtScoreMax")` 会崩
- **做法**: comScoreMine 走独立的 updateSelfScore（只设 txtScoreNow + comProScoreMine）；setScoreCom 保留只给 ComServer（其他服务器列表项）用——ComServer 仍有 IsComplete/txtScoreMax/progressScoreOther

### txtScore 阈值文本用语言表
- `txtScore:setTextById(38809, tier.ScoreRequire)` —— 走语言表 38809（带 `{1}` 占位符模板），比 formatScore 强：支持多语言、能带"军威"后缀。setTextById 第二参数替入模板占位符

### 删除 self._isReachThreshold 字段
- 它来自协议 `c_req_champion_server_score` 的 isReachThreshold 参数，原本只喂 comScoreMine 的 IsComplete。控制器没了→成死字段→删。注意 ComServer 列表项的 `info.isReachThreshold`（每服务器自己的字段）仍在 setScoreCom 用，没动

## 可复用模式

### ① getWidgetChild 多参数 = 逐层路径（高频通用坑）
看 `base/module/node/fguiNode/GComponent.lua:23` 实现：把多个参数当路径循环 `ud = ud:GetChild(name)` 下钻。
| 写法 | 行为 |
|------|------|
| `a:getWidgetChild("X")` | 只在 a 的**直接子节点**找 X |
| `a:getWidgetChild("X","Y")` | a→X→Y 两层路径，等价分层两次调 |

- 嵌套节点必须写全路径或分层取。本次 comRewardTier1~3 在 comScoreMine 内（孙节点），必须 `self:getWidgetChild("comScoreMine", "comRewardTier"..i)`
- **排错信号**: `attempt to index local 'xxx' (a nil value)` + 上一行是 getWidgetChild → 第一反应查节点是不是嵌套了一层没写路径
- 项目惯例: 旧 `comReward:getWidgetChild("comListItem", "listReward")` 就是双参数路径

### ② FGUI 道具格有两套独立角标体系
| 角标 | 控制方 | 设置方式 |
|------|--------|----------|
| 业务角标（拍卖/问鼎/联盟等） | 列表项外层组件的 Type 控制器 | `item:setControllerIndex("Type", x)` —— 本次 ItemLabel 走这条 |
| 属性角标（限时/新/品质Rank/兑换Exchange） | 道具格 comItem 自带，由 `UI_FUNCLIB.setComItemInfo` 读 Item 表自动设 | 外层 Lua **无法直接干预** |

- 调用链: `UI_FUNCLIB.setRewardItem` → `setRewardNormalItem` → `UI_FUNCLIB.setComItemInfo(com, params)`
- 即便外层 Type=0（无标签），道具格自带的限时/品质角标照样显示

### ③ setTextById(langId, 占位符实参) 多语言占位符
- `SeasonBudgetBornS8.lua:84` 等多处同模式：`setTextById(38775, 字符串/数字)`
- 比拼字符串 `setText(formatScore(x))` 更标准，支持多语言 + 后缀

## 注意事项
- **拼写坑**: 列表节点 `comListItemTire1`（Tire 不是 Tier，三个档位复用同一 ComRewardTier 模板所以同名）；角标字段 `ItemLabel`（双 l，数据表注释误写成 ItemLable 单 l，代码必须照数据实际拼写）
- **角标魔法数字依赖 FGUI 控制器状态顺序**: ComItem Type = `[无标签,本服拍卖,联盟问鼎]`，ItemLabel 值 0/1/2 直接对应索引。美术若调整 Type 控制器状态顺序会静默出错，建议代码留一行注释钉死这个契约
- **getValueByKey 的返回**: `content[key].Value1 or Value2 or Value3 or Value4`。Const[10/11/12] 配的是 Value3（奖励数组），所以 getValueByKey(10) 返回奖励列表；Const[7] 配 Value1（标量）返回数值
- **主面板已无详情面板入口**: 删 initRewardPreview 后，`PANEL.create(nil,"ACT_1093_REWARD",..)` 跳转没了。详情面板 Act1093Reward.lua 仍存在（读旧 Const[4/5/8/9]），如需从主面板进入要另加入口
- **ComRewardTier 控制器**: `IsComplete[未达成(0),已达成(1)]`，到档 setControllerIndex("IsComplete",1)，已达成图标 Image n4 由 gear 自动显示
- **ComItem groupType gear**: `Disp:Type[本服拍卖,联盟问鼎]` —— Type=0 时整个角标组隐藏，1/2 才显示对应文字（gearText 切换）

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | `s5~s9/panel/activity/Act1093.lua` |
| 数据表 | `autocode/ActReward/Act1093.lua`（Const + Reward + TimeBegin 三表，ignoreSeasonExtend=true 全赛季共用） |
| 详情面板(未改) | `s*/panel/activity/Act1093Reward.lua` |
| FGUI 层级 | `.claude/fgui_hierarchy/Act1093.md` |
| 渲染基函数 | `s*/module/uifunclib.lua`（setRewardItem@1225 / setComItemInfo@228 / setRewardNormalItem） |
| 节点查找基类 | `base/module/node/fguiNode/GComponent.lua`（getWidgetChild@23） |
| 协议 | `for_caller.s_req_champion_score_rank` / `s_req_champion_server_score` → `c_req_*` 回包 |

## 已知问题（已核实事实）
- 道具 17271（巅峰服头像框）/17273（巅峰服个人界面）Item 表 `Time=30`，作为 Const[11]/[12] 档位奖励时，`setComItemInfo` 检测到 `isAdornItem=true` 且 `getItemTime != ADORN_FOREVER_TIME` → 自动设道具格 `Time` 控制器=1 显示"限时"角标。这是道具格属性角标，与 ItemLabel 控制的 Type 角标（拍卖/问鼎）相互独立，外层 Lua 改不掉。是否去除属产品/美术决策（Item 表 Time 字段或 setComItemInfo 逻辑层面处理）。
