---
project: dressup
date: 2026-08-13
seasons: autocode/DressUp/DressUpConfig.lua 全赛季共享
description: getChampionMedalIcon 加 level clamp(#tbl)，防 officialLv>3 时聊天勋章图标查不到
related_projects:
  - project_item
---

# 聊天勋章图标 getChampionMedalIcon level 越界保护

## 本次任务
巅峰服勋章(22003)在聊天频道"有时候显示不出来"——服务端 officialLv 可能返回 >3（ChampionMedal 配置只有3阶），`getChampionMedalIcon` 按 level 精确查表落空 → 返回 nil → `setUrl(nil)` 不显示。加 level clamp 修复。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | autocode/DressUp/DressUpConfig.lua `getChampionMedalIcon` L275-277 | 加 `if level > #tbl then level = #tbl end`，level 超阶时钳制到最高阶 |

## 关键决策
### 用 #tbl 而非硬编码 3
- **选了**: `if level > #tbl then level = #tbl end`
- **原因**: ChampionMedal sheet 是 autocode 连续数组 `{[1],[2],[3]}`，`#tbl` 可靠返回 3；策划以后加第4阶不用改代码
- **没选**: `if level > 3 then level = 3 end`（硬编码魔法数字，配置加阶会过时，且和荣绶 getOfficialMedalIcon 写法不一致）

## 根因 & 排查方法
- **现象特征**: "有时候显示不出来" → 概率性、暗示和玩家数据相关（officialLv 偶尔超阶），不是必现崩溃
- **根因**: `getChampionMedalIcon` 用 `info.Level == level` 精确匹配，ChampionMedal 只有 Level 1-3，level=4/5 时查不到
- **同类隐患排查**（扫 DressUpConfig.lua 所有"按 level/cnt 查表"函数）：
  | 函数 | 匹配方式 | 越界风险 |
  |---|---|---|
  | getChampionMedalIcon | 精确 `==` | ✅已 clamp |
  | getOfficialMedalIcon(荣绶5阶) | 精确 `==` | ❌同源未 clamp（见已知问题）|
  | getTitlePicNameByCnt/getTitleEffectByCnt | 范围 `winCnt >= info.TopCnt` + `tbl[1]` 兜底 | 天然健壮，无需 clamp |
  | getTopCntConfByKind | 按 kind 查 | 不涉及 level |
- **方法论**: 精确 `==` 匹配的查表函数，level 必须 clamp；范围匹配（`>=`）天然健壮。新加按 level 查表的函数，优先考虑范围匹配或加 clamp

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | autocode/DressUp/DressUpConfig.lua |
| 调用方 | s6/panel/chat/chatLibrary.lua（setComOfficialAndChampionMedal → getChampionMedalIcon，仅 s6 接了巅峰服）|
| 配置表 | DressUpConfig.ChampionMedal sheet（3阶 Kind=22003，**聊天图标专用**；与 Act1093.ChampionMedal 面板列表是两个数据源，勿混淆）|

## 已知问题（已核实，未改属项目决策）
- `getOfficialMedalIcon`（荣绶 OfficialMedal 5阶，[L263-271](Assets/StreamingAssets/script/autocode/DressUp/DressUpConfig.lua#L263)）同源未加 level clamp，officialLv>5 时荣绶聊天图标会查不到。本次按用户决定未改。
