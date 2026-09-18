---
project: act1105_fishing
date: 2026-09-07
seasons: 仅 s9（act1105 在 s1/s3/s5/s6/s7/s8/s9/s1001 有同名拷贝，本次未同步其他赛季）
description: Task 面板按 RewardPlayTime 假显示鱼饵道具3381 + 「第4个图标不显示」GList 布局/溢出方向错配根因排查（源码级）
related_projects:
  - project_fgui_package
---

# 钓鱼 Act1105 (s9) - 假鱼饵奖励显示 + GList 显示不出排查

## 本次任务
任务面板 rewardList 追加假鱼饵图标（道具 3381 × RewardPlayTime 数量，纯显示不参与发奖），并排查「第 4 个图标加进去不显示」的 FGUI 根因。

## 需求背景（鱼饵→次数体系）
- 2026-09-01 鱼饵体系已改为每日次数 playCnt：服务端按 Task 配表 **RewardPlayTime** 字段发钓鱼次数，**不发 3381 道具**
- Task 的 Reward 数组（真奖励 18001/3001/3323 共 3 个）不含 3381 → 玩家看不到"完成任务送次数" → 需求：按 RewardPlayTime 数量**假显示**一个 3381 图标
- 当前配表：Task[1] RewardPlayTime=0（不显示），Task[2~4]=10；BookTask 2~5 档=15（本次不做）

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| Edit | s9/panel/activity/act1105/Act1105Task.lua | taskItemRenderer 的 Reward 循环后追加假鱼饵 addItem（50-58 行） |

最终代码（与真奖励同一条渲染链，临时构造 table）：
```lua
-- 鱼饵3381假显示: 服务端按 RewardPlayTime 发钓鱼次数而非道具, 这里补一个假道具图标告知玩家
local playTime = task.conf.RewardPlayTime or 0
if playTime > 0 then
    rewardList:addItem(UI_FUNCLIB.createRewardItem({
        reward_type = COMMON_CONST.REWARD_TYPE_ITEM,
        item_type = 3381,
        item_count = playTime,
    }))
end
```

## 关键决策
### 假显示实现方式
- **选了**: 渲染层临时构造 rewardInfo 传 createRewardItem（与真奖励完全同链：reward_function[REWARD_TYPE_ITEM] → createRewardNormalItem → setComItemInfo，点击弹正常道具 tip）
- **没选**: insert 进 task.conf.Reward（配表是 DATA_ACTIVITY_1105 全局共享实例，污染会跨渲染叠加）
### 3381 取值
- **选了**: 硬编码 3381
- **没选**: Const[23]（鱼饵改次数时已废弃，字段有被配表删除风险）
### 显示条件与范围
- `RewardPlayTime > 0` 才显示；`or 0` 兜底漏配新任务
- 只改 Task 面板；图鉴 BookTask 不做（用户确认）——Book 的 rewardItemRenderer 只渲染进度%和达成态、**不从配表渲染 Reward 列表**，要做需先查 FGUI 结构另定方案

## 排查记录：第 4 个图标不显示（本次最有价值）
现象：代码生效（协议/渲染无报错）但 Task[2~4] 鱼饵图标不可见。逐层排除链，全部 ✓ 直到 FGUI 层：
1. 配表 RewardPlayTime=10 ✓（autocode/ActReward/Act1105.lua 全项目唯一拷贝；DATA_ACTIVITY_1105 由 global.lua 注册指向它）
2. Item 表 3381 存在 ✓（「钓鱼小游戏鱼饵」Available=1, Item.lua:21433）
3. 渲染链 ✓（真假道具同路，无按 item_type 特殊失败分支）
4. 环境 ✓（s9 + 客户端重启；⚠️ act1105 有 8 份赛季拷贝，登录服务器决定加载哪份）
5. **根因 = FGUI 布局 ✗**

### 根因（源码级，Assets/FairyGUI/Scripts/UI/GList.cs）
- 原 UI 配置：rewardList = **横排流动(FlowHorizontal) + 溢出处理=水平滚动**，视口 345×109（正好 3 个 106px 图标）
- 流式换行判定 `curX + child.width > viewWidth`（GList.cs:2695-2696）→ 第 4 个**换行掉第二行 y≈109+**（内容垂直溢出）
- 水平滚动的视口 mask 裁剪 + 只能水平滚 → 垂直方向**永远滚不到**第二行 → 完全消失
- **本质：内容溢出方向（垂直）与滚动允许方向（水平）错配**
- 策划修复：布局改**单行横排(SingleRow)**（永不换行、child.x 累积，GList.cs:2600-2616）→ 溢出方向变水平与滚动一致 → 第 4 个**戳出行右边缘、可见一部分**（视口宽度仍不足）
- 诊断手法：临时 `rewardList:setWidth(465)` 拉宽视口验证（流式按视口宽换行→不换行→显示），确认后删除。**setWidth 诊断法对布局问题通用**

### GList 布局速查（UpdateBounds 非虚拟分支）
| 布局 | 子项定位 | setWidth 拉宽效果 |
|---|---|---|
| 单行横排 SingleRow | x 累积，永不换行 | 位置不变，视口变宽露出 |
| 横排流动 FlowHorizontal（列数=0） | 按视口宽度换行 | 不再换行，回到第一行 |
| 横排流动 + 列数>0 + 自动调整子项 | 按个数换行+按比例压缩填满 | 无效，只改压缩比例 |

## 注意事项
- **fgui_hierarchy 导出坑**：exporter 递归展开组件实例 → 同一模板 URL 出现多次 ≠ 多处引用（定义 1 次 + 每个实例展开 1 次），数 URL 出现次数会误判复用。本次误判 ComRankReward 被 Rank 复用；实际两套行模板互不影响：Task 窗口→listLevel(ComListReward v7rfj 实例)→条目 ComRankReward(v7rfk)；钓鱼 Rank 窗口→comListRank(ComListRank v7rfg 实例)→条目 ComRankInfo(v7rfh)
- "list 能滑动"不是 GList 默认能力：滚动是每个列表的**溢出处理**配置，小奖励列表常是事实静态列表
- 行模板空间账（ComRankReward 行宽 820）：txtDesc(20~253) + 进度文字(259~356) + rewardList(x=395 宽 345 装 3×106px)；4 个图标需 ≈460，右侧仅 425 → 需拉宽+左移起点
- 排查此类"改了没效果"先分清：**代码没加载**（赛季拷贝/重启）vs **代码执行了但显示层裁剪**（无报错+行为与旧版一致 → 查 FGUI 布局）

## 已知问题（已核实事实）
- 策划改单行横排后，第 4 个鱼饵图标戳出行右边缘只显示一部分（视口宽度不足 460）。客户端代码已就绪，UI 把 rewardList 拉宽（≥460+左移起点）后即完整显示，**客户端无需再改**

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s9/panel/activity/act1105/Act1105Task.lua |
| 配表 | autocode/ActReward/Act1105.lua（Task sheet: Reward + RewardPlayTime） |
| 道具表 | autocode/Item.lua（[3381] 钓鱼小游戏鱼饵） |
| 渲染 API | s9/module/uifunclib.lua（createRewardItem / reward_function 分发表） |
| 模块注册 | s9/module/global.lua（DATA_ACTIVITY_1105 → autocode/ActReward/Act1105.lua） |
| FGUI C# | Assets/FairyGUI/Scripts/UI/GList.cs（UpdateBounds 布局算法） |
| FGUI 结构 | .claude/fgui_hierarchy/Act1105.md（Task / ComListReward / ComRankReward） |
