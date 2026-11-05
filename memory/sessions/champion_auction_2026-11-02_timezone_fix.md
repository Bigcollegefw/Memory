---
project: champion_auction
date: 2026-11-02
seasons: s1, s3, s5~s10, s1001 (s2/s4 赛季线已弃用，未同步)
description: 跨服拍卖时间显示补时区换算(getTimeInWeek + getDiffTimeZone) + [utc]/[t] 文本时区标记机制全解 + 3 处记忆过时更正
related_projects:
  - project_champion_auction
---

# 跨服拍卖 (s5 改动 / 机制全赛季通用) - 时区换算修复与文本标记机制

## 本次任务
跨服拍卖面板时间显示漏了时区换算（海外设备显示的开拍/结束钟点偏差 |本地时区−服务器时区| 小时），对齐联盟拍卖表现：在 dataMgr `getTimeInWeek` 拼 `os.time` 前给 hour 加 `TIME_UTILS.getDiffTimeZone()`。另弄清策划说的"文本配上自动算时区" = Language 表 `[utc]`/`[t]` 标记机制（语言层，客户端零代码）。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | `s*/panel/championAuction/championAuctionDataMgr.lua` | `getTimeInWeek` 内、24点特判之后加 `hour = hour + TIME_UTILS.getDiffTimeZone()` |

已同步 **s1, s3, s5~s10, s1001 共 9 个赛季**（2026-11-02 grep 验证各赛季该行均在）。s5 为用户手改（AI diff 对比 s6 验证为该文件唯一改动），其余赛季随后批量同步。**s2/s4 未同步——这两条赛季线已不用**。

## 时区机制全景（本次核心知识）

### 基础设施 TIME_UTILS（base/module/time/timeUtils.lua，base/global.lua:85 注册为全局模块）
| 函数 | 作用 |
|------|------|
| `getTimeZone()` | 设备本地时区（含夏令时 +1，首次调用后缓存） |
| `getTimeZoneServer()` | 服务器时区：东南亚代理 7 / 韩国代理 9 / 默认 8（缓存） |
| `getDiffTimeZone()` | 本地 − 服务器，配置表钟点换算的标准入口 |
| `convHourToLocal(h, keepHour24)` | 服务器钟点 → 本地钟点，keepHour24 保证 0 点显示成 24 |
| `getUtcTimeByServerTimeTbl(tbl)` | 表配置 {y,m,d,h}(服务器语义) → 绝对时间戳，内部 `hour + getDiffTimeZone()` |

### 原理
配置表 `Const[15]` 的 `(weekday, hour)` 是**服务器时区**钟点；Lua `os.date/os.time` 按**设备本地时区**解释。拼时间戳前必须 `hour + getDiffTimeZone()`，显示时才落在玩家本地钟表正确时刻。

### 三层时区处理体系（互补，各管一层）
1. **代码层-时间戳计算**（本次修复）：联盟 `UnionAuctionNew.lua` L862-905 `calculateBuyStageEndTime/calculateShowStageEndTime` 的 `hour + TIME_UTILS.getDiffTimeZone()` 模式；跨服在 dataMgr `getTimeInWeek` 同款
2. **语言层-`[utc]` 标记**（language.lua L128-142 `utcReplace`，`getStringById` L207 自动调用）：只加标签**不换数字**。亚洲海外代理包(`FUNCLIB.isRastarAsianProxy`) → 替换为 `(UTC+7)` 式标签（38937 模板 `(UTC%s)`）；国内包 → 直接删除
3. **语言层-`[t]19:00:00[/t]` 标记**（L98-121 `timeZoneRepl`）：**真换算数字**。epoch trick：`totalSec = (配置钟点 − 服务器时区) * 3600`，`os.date` 本地渲染 → 显示 = 配置 + diff。支持 `[t timezone=-3]` 指定源时区

### 验证过的数值例子（s5 Const[15] 实值）
韩国服(+9)/国内设备(+8)，diff=−1：
- 竞拍 `{7,19}`：hour = 19−1 = 18 → 显示周六 18:00 ✓（19:00 首尔 = 18:00 北京）
- 结束 `{1,24}`：24点特判 → 次日 0 点 → 再 −1 = −1 → `os.time` 规范化回前日 23:00 ✓

## 关键决策
### 换算点选 getTimeInWeek 的 hour（而非各调用处）
- **选了**: `getTimeInWeek` 内 24 点特判后一行，覆盖 `getEndTime`/`getStageStartTime`/`getCurAuctionStartTime` 全下游
- **原因**: 所有自算时间戳的唯一汇聚点；banner `txtDateEnd/txtTimeEnd`（refreshTime L350）、阶段时间轴 `txtDate/txtBegin`（itemRendererTime L729）全走它
- **没选**: 逐调用处加（散、易漏）

### 24 点特判之后再加 diff
- **选了**: 先按服务器语义把 24:00 转次日 0:00，再加 diff
- **原因**: 语义清晰；hour 越界（负数/≥24）由 `os.time` 自动规范化兜底，绝对时间戳仍正确——联盟 `12 + diff` 同款依赖，项目既有实践
- weekday 对齐逻辑不动：本地语义 refDate + 对齐天数 + os.time 规范化，最终绝对时刻等价正确

### 文案时区不写代码，交给策划配 `[utc]`/`[t]`
- **原因**: 语言层标记 `getStringById` 自动处理，客户端零代码。联盟即"文案 [utc] + 面板本地换算"组合，跨服修复后两边对齐

## 注意事项
- `TIME_UTILS` 是 global.lua 注册的全局模块，DataMgr 可直接用（与 SERVER_TIME/GLOBAL_MGR 同机制）
- 倒计时 `txtCd` 用 stageLeftTime 相对秒数、阶段号 stage 服务端下发——均与时区无关，不要动
- 各赛季 dataMgr 同构但行号两档（grep 验证）：s5/s6/s7/s8 的时区行在 **L406**（getEndTime 引用 418/430）；s1/s3/s9/s10/s1001 在 **L397**（getEndTime 409/421）——定位时按档查
- 批量竞价勾选存档 key 走 `getCurAuctionStartTime()`（经 getTimeInWeek），时区修复上线当期 key 漂移、已勾选列表清空一期；预览红点 key（recvTime+leftTime）不经 getTimeInWeek，不受影响
- Act1114 `Const[15]` 的 weekday 直接 `weekday - refDate.wday` 对齐（Lua wday 语义 1=周日）；老 s8 ChampionAuction 表是 1=周一、需 `(weekday%7)+1` 转换——换表后旧转换已注释，两表 weekday 语义不同
- 语言文案里的钟点是写死数字，不跟 Const[15] 联动；改排期需策划手工同步文案（[utc] 只标注时区，不改数字）
- s5 `Const[15]`: 预览{5,12} 竞拍{7,19} 流拍{7,20} 公示{1,12} 结束{1,24}（与 s8 时期记忆值 {4,12}/{5,19}... 不同，以 Act1114 现值为准）

## 记忆过时更正（本次核实）
1. "仅 s8 有" → championAuction 目录 **s1~s10+s1001 全存在**，dataMgr 同构（协议注册/数据表引用逐赛季 grep 一致）；其中 **s2/s4 赛季线已弃用**（用户确认，本次同步也未含这两个）
2. 协议 `c_req_cham_auc_info_begin` → 全赛季统一 `c_req_cross_auc_info_begin`（registerNetEvent 名）
3. 数据表 `autocode/ChampionAuction.lua` Const → `DATA_ACTIVITY_1114` = `autocode/ActReward/Act1114.lua` Const（同名 `getStatusTimeTbl` L551；拍品表 ChampionMultiple → ItemPutOn，同文件 L86 起）

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | `s5/panel/championAuction/championAuctionDataMgr.lua`（getTimeInWeek L397-411） |
| 时区基础设施 | `base/module/time/timeUtils.lua`（全局注册 `base/global.lua:85`） |
| 文本时区标记 | `base/module/language/language.lua`（utcReplace L128 / timeZoneRepl L100 / getStringById L207） |
| 联盟参考实现 | `s*/panel/union/UnionAuctionNew.lua`（calculateBuyStageEndTime L862 / calculateShowStageEndTime L885） |
| 数据表 | `autocode/ActReward/Act1114.lua`（Const[15] L71-83，getStatusTimeTbl L551；另有 Act1114Mod.lua 变体） |
| 面板显示入口 | `s5/panel/championAuction/ChampionAuction.lua`（refreshTime L350 / itemRendererTime L729） |
