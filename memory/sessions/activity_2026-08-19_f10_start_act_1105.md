---
project: activity
date: 2026-08-19
seasons: 全赛季通用 (base + autocode；1105 面板本体在 s8)
description: 1105 钓鱼大赛不在 F10 开活动列表的排查：根因 Activity 表缺 ActType=1105 行，纯研究无代码改动
related_projects: []
---

# 活动系统 Activity 双表 (全赛季通用) - 1105 未进 F10 开活动列表排查

## 本次任务
排查 1105（钓鱼大赛）为何不在 F10 调试面板"开活动"列表里，加入需要什么条件。纯研究，无代码改动。

## 结论
F10 开活动列表数据源是 `autocode/Activity.lua` 的 **Activity sheet**（不是 ActType sheet）。1105 只配了 ActType sheet（类型表有），Activity sheet（实例表）缺行——1100~1109 里唯独没有 1105。用户确认配置行后续会补（策划加表）。

## 完整调用链
```
F10 按键 → base/module/debug/userDebug.lua:11 ([KeyCode.F10] → qcf10.lua)
  → qcf10.lua:286-293 load_qcdata() → base/module/debug/qcdata.lua
  → qcdata.lua:3361 "开活动▼" → create_act() (qcdata.lua:186-200)
  → Import("autocode/Activity.lua").getAllAct() = GetContent("Activity")
  → 遍历 Activity sheet 每行 (key=actId) 生成按钮 "actType_活动名"
  → 点击: s_wiz_command("start_act <actId>,0,<持续秒数>") + 3秒后 s_req_act_list()
```

## 改动文件
无（纯排查）。

## 关键事实
| 事实 | 位置 |
|---|---|
| ActType 表有 1105（钓鱼小游戏, Split=0） | autocode/Activity.lua:684 |
| Activity 表 (actId 1~131) 无 ActType=1105 行 | autocode/Activity.lua:742-3262 |
| 1104 参考行（星石抽取, actId=126, 含全字段） | autocode/Activity.lua:3141-3160 |
| "钓鱼大赛" 文案已存在 id=111333 | autocode/Language/CN/11.lua:4122-4124 |
| 关活动 stop_act 同结构 | qcdata.lua:201-215 |

## 加入条件（当时给出的方案）
1. 策划在 Activity 表加一行：`ActType=1105, Name=111333`（其余字段照同类活动：ActDiscript/Image/ImgTitle/ListType/NewServer/Priority/ShowType/CalendarBlock）
2. autocode 是导表生成的，手改 lua 当时生效但会被下次导表覆盖——走策划加行+重新导表流程
3. start_act 是服务器 GM 命令，服务端也要有 1105 活动配置才能真正开启（客户端协议层 s8 netpconf.lua 已有 1105 条目，就绪）

## 注意事项
- Activity.lua 是双语义表：ActType sheet（类型, key=actType, 字段 Split）vs Activity sheet（实例, key=actId, 字段 ActType 指回类型表）。查"活动为什么没出现"先分清查的是哪个 sheet
- F10 列表按钮文案 = `actType .. "_" .. Name 文案`；actId 与 actType 是两个概念，start_act 用的是 **actId**（Activity sheet 的 key），不是 actType
- getAllAct() 无任何过滤（Close=1 的行也会出现在 F10 列表）
- 1105 面板代码在 s8/panel/activity/act1105/（Act1105/Act1105Fishery/Act1105Book/Act1105Rank/Act1105Task），入口 PANEL.create("ACT_1105_FISHERY") 等

## 关联文件
| 角色 | 路径 |
|------|------|
| 数据源（核心） | Assets/StreamingAssets/script/autocode/Activity.lua |
| F10 入口 | Assets/StreamingAssets/script/base/module/debug/userDebug.lua |
| F10 主面板 | Assets/StreamingAssets/script/base/module/debug/qcf10.lua |
| GM 工具合集 | Assets/StreamingAssets/script/base/module/debug/qcdata.lua |
| 1105 面板 | Assets/StreamingAssets/script/s8/panel/activity/act1105/ |

## 已知问题
- Activity 表缺 ActType=1105 行，1105 不出现在 F10 开活动列表；用户确认后续会补配置（策划侧），无需客户端改动。