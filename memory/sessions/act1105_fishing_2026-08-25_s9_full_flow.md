---
project: act1105_fishing
date: 2026-08-25
seasons: s9 (s8 有同源过时版本)
description: D-1105 钓鱼小游戏全流程接入——7 面板+6 组协议+配置表驱动，从需求分析到 s9 落地
related_projects:
  - project_ui_panel_pattern
---

# 钓鱼小游戏 Act1105 (s9) - 全流程接入

## 本次任务

D-1105 周年庆 QTE 溜鱼玩法从需求文档（.claude/requirements/D-1105-钓鱼小游戏.md，需求源含交互图红字转录）到 s9 可跑通全流程：主面板→渔场选择→溜鱼玩法→结算→图鉴/排行/任务外围三系统，协议全家 + Fishery/Fishs/Rarity/Const/Task/BookTask/Rank 配置表驱动。

## 改动文件（s9 为准）

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 新增 | s9/panel/activity/act1105/*.lua (8个) | Act1105(主,SUB_COM)/Fishery/Game(FULL_SCREEN)/Book(FULL_SCREEN)/Rank/Settle/Task/Menu(WINDOW) |
| 修改 | s9/panel/Conf.lua:374-381 | ACT_1105 + FISHERY/BOOK/RANK/TASK/GAME/MENU/SETTLE 七条注册，GAME/FISHERY/BOOK 带 notBlur=true，MENU/SETTLE 带 notMaskTouch=true |
| 修改 | s9/module/global.lua | 注册 DATA_ACTIVITY_1105 → autocode/ActReward/Act1105.lua |
| 修改 | s1/common/const.lua | 补 INVALID_WEIGHT（用户自行添加，值 -1 对齐服务端） |
| 数据 | autocode/ActReward/Act1105.lua | 策划配置表 svn 导出，本会话多次改版（OpenDays 稀疏化、Task.Target 数字化） |
| FGUI | guiTemplate/Act1105 包 | UI 同学持续迭代；.claude/fgui_hierarchy/Act1105.md 需 Unity 里 FGUI>Export 重跑 |
| 过时 | s8/panel/activity/act1105/ | 同源旧版，Fishery 的 OpenDays 判定仍是星期版（已确认语义过时，以 s9 为准） |

## 关键决策

### 结算时序（服务端定稿口径）
- **选了**: `s_start_fish(渔场id)` → `c_start_fish(isRare 难度)` → 客户端本地溜鱼 → `s_settle_fish(isSuc 1/0)` → `c_settle_fish(fishId, weight)` 服务端 roll 鱼和重量回传 → 客户端算评分
- **没选**: start 时下发鱼信息（协议没这字段）；客户端上报重量（防作弊）
- 评分公式（D196，客户端算）: `⌊Rarity[Fishs[fishId].Rarity].Score × (1 + weight / Fishs[fishId].maxWeight)⌋`

### 失败哨兵处理
- `c_settle_fish` 带 `fishId==COMMON_CONST.INVALID_ID` 或 `weight==COMMON_CONST.INVALID_WEIGHT` → 走失败结算（服务端校验不过时不给鱼）
- Game 的回包处理有 `_pendingWin` 守卫：只有发过 `s_settle_fish(1)` 才认成功回包，防 `s_settle_fish(0)` 的失败回包误开成功界面
- Menu 的 btnExit 退出也发 `s_settle_fish(0)`（中途弃竿按脱逃记账）

### 页面基类选型
- 主面板 SUB_COM（嵌 Activity 聚合框架，`InitFunc(actId, startTime, endTime)` 由框架传入）
- Game/Fishery/Book = FULL_SCREEN + `notBlur=true`（opaque 分支关 UIBlurCamera 模糊管线，省一台相机；"整页用 FULL_SCREEN、浮层用 WINDOW"是项目惯例）
- Rank/Task/Settle/Menu = WINDOW；Settle/Menu 加 `notMaskTouch=true`（防结算/暂停时误点关闭）

### 溜鱼玩法结构（Game.lua 491 行最终形态）
- GameState 四态控制器驱动：0 抛竿前→1 抛竿后(随机咬钩 Const5-6s)→2 上鱼时(提杆窗 Const4 + QTE 缩圈)→3 溜鱼(倒计时 Const7+完美加时 Const19)→4 结算
- 四方向纯计时状态机（FISH_DIRS 表），长按得分 Const8/秒、点按 Const9/次、单次得分上限 Const12、力竭休整 Const21
- **spine(e50014) 是唯一表现层**（idle/paogan/{皮}_shanggou/{皮}_{zuo,you}dian|chang/shougan 片段；皮前缀按 isRare: hei/jin）——曾实现贝塞尔分段鱼竿+鱼线绘制后整体废弃，勿回头参考
- 震屏 = impulse(点按冲击) + cont(长按正弦) 作用在 ComScene 分组 XY
- 鱼方向状态机无坐标位移，纯计时；判定全本地，服务端只在结算时校验

### 图鉴选中不重建列表
- 虚拟列表 `setItemsNum(0)→setItemsNum(n)` 全量重建会**滚回顶部**；选中变化改用 `item:setExtValue("fishId")` + `visitChildren` 只刷可见项 `isSelected` 控制器
- 全量重建只留给：切页签 / 收到新数据

### OpenDays 语义（策划两改口，最终版）
- 稀疏表只标**关闭天**（值0，缺省=开放，空表=天天开）
- key = **活动开启第 N 天**（不是星期几）：`getActDayIndex() = floor((now - actStartTime)/86400) + 1`，startTime 从主面板 `_startTime` 取（Activity 聚合面板 `showSubPanel` 从服务端 act_base_info 传入），`startTime<=0` 哨兵防御返回 1

## 可复用模式

```lua
-- 协议三段式排行(同 Act1070Rank): begin(我的名次)→分批推列表→end 收尾 setItemsNum
-- taskList 数组遍历: pto arg_list 第三参 0 = 数组字段(如 {"bookRwd","number",0})
-- for_caller 是懒加载魔法表(initnetwork.lua metatable), 协议进 netpconf 即可直接调, 无需生成

-- 30fps 帧循环驱动(溜鱼/QTE/震屏):
self:createFreTimer(function(_, dt)   -- 第一个参数是 handler 实例, 真实 dt 在第二参
    dt = math.min(dt or 1/30, 0.1)    -- 帧尖峰钳制
    self:updateFrame(dt)
end, 0)                                -- interval=0 => 每帧

-- 长按检测(防手指滑出按钮丢事件):
btn:setTouchBeginFunc(function(ctx) ctx:CaptureTouch(); self._holdBtn = name end)
btn:setTouchEndFunc(function() ... end)

-- Slider 进度条(禁玩家交互):
slider:setMaxValue(cap); slider:setValue(v)
slider:setDragEnabled(false); slider:setChangeOnClickEnabled(false)

-- 跨面板调用: PANEL.getPanel("ACT_1105_GAME"):restart() / PANEL.closeImmediate(...)
-- 资源路径: assets/res/ui/act1105/fishs/%s.png、.../fishs/showpanel/%s.png、.../fishery/%s.png (extGLoader setUrl 直读)
-- labelTitlePanel: setControllerIndex("resources", 7)=隐藏资源条; Return2 手动绑 close(FULL_SCREEN 无自动关闭钮)
```

## 注意事项

- **编辑姿势**: 用户会高频改同一文件，Edit 前必 Read 拿最新态；CRLF 文件 Edit 匹配失败→cat -A 查不可见字符
- **s8/s9 双版本**: 活动已流到 s9，s8 是过时快照（Fishery isOpen 星期版）；后续改动只动 s9
- **FGUI 包高频迭代**: 层级导出易过期，写绑定前用 bytes 字符串表核实节点名（`grep -l 节点名 包目录/*_fui.bytes`）；UI 改完提醒重跑 FGUIHierarchyExporter
- **结算重开链路**: Settle btnRegame → Fishery._curFisheryId 重发 s_start_fish → Fishery 的 c_start_fish 监听 PANEL.create 重建 GAME（同名面板 create = 销毁重建）
- **红点未接**: 任务/图鉴图标红点框架方案已定（RP_ACT_1105 子模块 + CHILD_CONF），待 actId 确定后实施；c_sync_act_red_point 只管活动级红点，粒度不够

## 关联文件

| 角色 | 路径 |
|------|------|
| 需求源 | .claude/requirements/D-1105-钓鱼小游戏.md |
| 面板 | s9/panel/activity/act1105/（8 文件） |
| 配置表 | autocode/ActReward/Act1105.lua（GetContent("Fishery"/"Fishs"/"Rarity"/"Const"/"Task"/"BookTask"/"Rank"） |
| 协议 | s9/common/protocol/activity/fishing/（10 个 pto）+ tbl/{fish_task_info,fishing_rank,colloction_info}.tbl |
| FGUI | guiTemplate/Act1105/ + .claude/fgui_hierarchy/Act1105.md |
| 模板参照 | s1/panel/activity/act1070/（Game/Rank/主面板全套） |

## 已知问题（已核实事实，中性记录）

- Menu 暂停只弹窗不停表（文件头注明"暂停逻辑待接入"），GAME 倒计时/衰减在菜单打开期间继续
- 主面板 `updatePanel(actLeftSec, bestWeight, rank)` 无协议驱动入口（活动信息协议未定），Score/Rank 控制器在 FGUI 里无挂载文本节点
- 图鉴 isNew 角标恒为否（协议无首钓时间字段）；分享至聊天频道无按钮节点；栖息水域 fisheryList / 轶闻 fishDiscript 两个 List 未渲染（addItem 需传实例，无参 API 不存在）
- Task 表 Target 字段曾是 {target=x} 结构后改为纯数字（表改版），Book 的 BookTask.Target 仍是小数(0.2/0.4→渲染×100 取整)
- Rank 的 txtActScore 显示原始 score 未格式化（若为重量浮点需 %.2f）
