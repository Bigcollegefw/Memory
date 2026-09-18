---
project: cultivation_guide
date: 2026-08-20
seasons: s1~s9, s1001 全赛季（s8 先改，其余赛季已同步，行号一致 268）
description: 培养攻略"阵容进阶"tab 新增首占榜跳转入口(Jumps[13]/38859)，resLevel<6 不显示，点击经 OPEN_PANEL 跳 RANK 首占榜并定位当前土地等级页签
related_projects:
  - project_jump_lib
  - project_rank
  - project_resGround
---

# 培养指引 CULT_GUIDE - 新增首占榜跳转入口 (Jumps[13])

## 本次任务
打资源地弹出的培养攻略(CULT_GUIDE)面板，"阵容进阶"(k==3) tab 跳转列表末尾新增一行（文案 id 38859，策划已配 Jumps[13]），点击跳转 RANK 面板首占榜(STATE.USER_OCC)并定位当前土地等级页签；resLevel<6 不显示；无解锁门槛（出现即可点）。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `s*/panel/cultivation/CultivationGuide.lua:8` | 顶部新增 `local RANK_STATE_USER_OCC = 99999`（Rank.lua 的 STATE 是 local 拿不到，调用方自定义，仿 EleganceMainUI `RANK_STATE_USER_FENGHUA=16` 先例） |
| 改 | `s*/panel/cultivation/CultivationGuide.lua:223-225` | k==3 动态列表末尾 `if resLevel >= 6 then table.insert(jumpList, 13) end`（resLevel 是函数顶部 local，闭包可直接用） |
| 改 | `s*/panel/cultivation/CultivationGuide.lua:268-273` | updateJumpList 加 jConfId==13 特例，动态填 `conf.Jump = {cidx=CONST.JUMP.OPEN_PANEL, params={"RANK", RANK_STATE_USER_OCC, self._resLevel}}` |
| 未动 | `autocode/CultivateGuide.lua` | Jumps[13] 策划已配 `JumpsDes=38859`；**故意不配 Jump**（等级运行时才知道）、**不配 ModuleType**（需求要求出现即可点，nil → unlocked=true） |
| 未动 | `s*/panel/Rank/Rank.lua` | occLev 定位接口直接复用 resGround_2026-08-17 成果，一行不改 |

## 关键决策

### 运行时参数走代码特例而非配表
- **选了**: jConfId==13 在 updateJumpList 里动态填 conf.Jump（仿 jConfId==10 主公详情先例）
- **原因**: "当前土地等级" = `self._resLevel` 是面板运行时参数，配表 params 是静态的，写死无法跟随
- **没选**: 配表静态 Jump（无法表达动态等级）

### 用 OPEN_PANEL(18) 而非专用 cidx
- **选了**: `params={"RANK", 99999, resLevel}` → openPanel → `PANEL.create(nil,"RANK",state,occLev)`，与 Rank `InitFunc(state, occLev)` 形状一一对应
- **原因**: RANK 就是纯 PANEL.create 打开，jumpLibrary 无专用包装也不需要
- **对照**: jConfId==10 用 HERO_DETAIL(20)，因为武将营地要走 `PANEL_HERO_CAMP.show` 的 3D 场景时序（HeroCamp.lua:615 先建英雄场景、等加载回调再建面板、退出清模型），且该 cidx 走 relativeHero 通道（params 被整体丢弃）

### 显示门槛 resLevel >= 6
- **选了**: 硬编码 6，在插入 jumpList 前拦截（13 不进列表 = 不渲染）
- **原因**: Rank 首占榜页签从 `OCC_MIN_DISPLAY_LV = 6`（Rank.lua local）起显示，<6 跳过去会被下限保护顶到 6 级页签，等级对不上不如不显示；与 resGround_2026-08-17 攻占排行榜按钮的门槛决策一致
- **没选**: 不设门槛（低级地跳过去定位错等级，体验差）

### 显示位置 = 插入位置
- k==3 列表不排序（updateJumpList 里 `if k ~= 3 then sortByKey`），插入顺序即显示顺序，13 插最后显示最后；其他 tab 有排序（unlocked 优先再按 id）

## 可复用模式

### 培养攻略新增跳转行全流程
1. 策划在 CultivateGuide 表 Jumps sheet 加行（JumpsDes=文案id）；运行时参数的行不配 Jump，要求无门槛的不配 ModuleType
2. 入口：k==3 走代码 `table.insert(jumpList, id)`；其他 tab 走 Cultivates 行的 JumpList 配表引用（不写就不显示）
3. updateJumpList 加 jConfId 特例填动态 conf.Jump（仅运行时参数需要）
4. 显示门槛在插入处 if 拦截

### 任意面板经 JUMP_LIB 跳 RANK 并定位等级页签
```lua
-- 99999 需调用方自定义 local（Rank 的 STATE.USER_OCC 是 local）
JUMP_LIB.jump(CONST.JUMP.OPEN_PANEL, "RANK", RANK_STATE_USER_OCC, occLev)
-- 等价 PANEL.create(nil, "RANK", 99999, occLev) → Rank:InitFunc(state, occLev)
```
occLev 接口全赛季已铺开（s1~s9, s1001 均为 InitFunc(state, occLev)）。

## 注意事项
- HERO_JUMP_CIDX（cidx=20/21）点击时 params **整体丢弃**、实参传 relativeHero；其他 cidx 走 `unpack(params)`。给武将类 cidx 配 params 无效
- params 必须是纯列表 `{"RANK", 99999, self._resLevel}`（无 nil 洞），unpack 才能正确展开
- 面板两个弹出场景 `doTodayConfirm`(战前 isPreWar=true) / `show`(战后，每天每等级一次) 都传 resLevel，行为一致
- k==3 动态 jumpList 组成：单一兵种按兵种插 11(步)/12(弓)，再 4、10、13(≥6级)

## 已知问题
- 硬编码 6 与 Rank.lua `OCC_MIN_DISPLAY_LV` 脱耦，现共三处（Rank.lua local / resGround·innerResGround 实体脚本 / 本面板×10赛季）。策划改首占榜起始页签等级时需人工同步。是否收敛为公共常量属项目决策，未处理。

## 关联文件
| 角色 | 路径 |
|------|------|
| 配表(autogen) | `autocode/CultivateGuide.lua`（Cultivates + Jumps 两 sheet，全赛季共用） |
| 面板(直接修改) | `s*/panel/cultivation/CultivationGuide.lua` |
| 跳转分发 | `s*/module/jumpLibrary.lua`（jump/openPanel/CIDX_TO_FIDX） |
| 目标面板 | `s*/panel/Rank/Rank.lua` InitFunc(state, occLev) |
| cidx 常量 | `s*/module/const.lua` JUMP 表（OPEN_PANEL=18） |
