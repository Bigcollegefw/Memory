---
project: dressup
description: 装扮系统(DressUp) - 勋章/称号/头像框等装扮的tab结构、数据双表、FGUI组件配合、跳转机制
---

# 装扮系统 DressUp (s2~s9 通用)

## 核心架构

### tab 三级结构
- **mainTab** (TAB.USER / TAB.BUILD / TAB.TROOP) → **subTab** (TAB.USER.ICON / TOP_CNT / ...) → **二级tab** (WDCtrlTab，目前仅问鼎tab有：问鼎次数 / 常规勋章)
- `TAB_CONF[mainTab].subs[subTab]` = `{ ctrl, upFunc, WDCtrlTab? }`
- `updatePanel` 按 `_curTab` 找 conf，conf 有 WDCtrlTab 则按 `_wdSubTab` 在 WDCtrlTab 里匹配 upFunc（找不到用 conf.upFunc 默认）
- `NOT_TAB[TAB.USER.OFFICIAL_MEDAL]=true`：勋章不是顶层 subTab，是问鼎tab(TOP_CNT)下的二级tab

### adornType = DressType
- `DATA_DRESSUP.getAdornType(adornId)` 直接返回 Costume 表的 `DressType` 字段（Mgr.lua: getAdornInfoById(adornId).DressType）
- DressType → tab 映射见 `TAB_TO_ADORNTYPE`。关键值：`ICON_TOP=12`(问鼎tab)、`OFFICIAL_MEDAL=22`(勋章tab)、`TITLE=1`、`ICON=0`...
- ADORN_TYPE 常量在 s1/common/const.lua `ADORN_TYPE` 表

### 数据双表（dressUpDataMgr）
- `_adornGotTbl[adornId]` = `{ endTime, gainCnt, colorId, officialLv }` — **拥有**（officialLv 是官职/勋章等级）
- `_adornUseTbl[adornId]` = `{ posIdx... }` — **使用中**（posIdx=INVALID_POS 表示无槽位类如勋章）
- 协议：`c_req_all_adorn`(全量gotList+useList) / `c_sync_adorn_info`(拥有增量,含officialLv) / `c_use_user_adorn`(装备) / `c_remove_user_adorn`(卸下)
- 查询：`isAdornGot` / `isAdornInUse` / `getAdornOfficialLv` / `getUsingAdornByAdornType`
- 协议→UI联动：每个协议处理往 `_hookQ` 推 `OnAdornDataChange`，定时器 flush → `HOOK.doHook` → DressUp 监听刷新

## 勋章 tab (OFFICIAL_MEDAL, DressType=22) 三种勋章
| adornId | 名称 | 等级驱动 | 配置表(数据源) | 列表容器 | ComMedal预览 |
|---|---|---|---|---|---|
| 22001 | 荣绶 | officialLv(1-5) | OfficialMedal.Level(5阶) `DATA_OFFICIAL_MEDAL.getAllLevelInfo()` | comOffMedal | kind=0 + OffMedal |
| 12002 | 风华 | score→rank(1-8段,24档) | DressupRankReward.Reward `DATA_DRESS_REWARD_RANK` | ComupFenghua | kind=2 + FenghuaMedal |
| 22003 | 巅峰服 | officialLv(1-3) | Act1093.ChampionMedal(3阶) `DATA_ACTIVITY_1093.GetContent("ChampionMedal")` | comChampionMedal | kind=1 + ChampionMedal |

- 面板级控制器 `offMedal`/`FengHua`/`Champion` 三选一显隐对应列表区
- **ComMedal** 一个组件装三种勋章图：`kind[官职勋章(0),巅峰服勋章(1),风华(2)]` 决定显哪个 Loader（iconOfficial/iconChampion/n5），再用 OffMedal/ChampionMedal/FenghuaMedal 控制器驱动 Icon 齿轮切阶图

## 跳转机制（物品详情→DRESSUP）
物品(如17279)详情点"预览" → `PANEL.create(nil,"DRESSUP",{jumpAdornId=DressId})` → `InitFunc(args)` → `tryInitJumpInfo`：
- `adornType = getAdornType(jumpAdornId)` → 在 `TAB_TO_ADORNTYPE` 反查设 `_curTab`
- 二级tab类（OFFICIAL_MEDAL、行军套装）需特判：`_curTab=父tab` + `_wdSubTab=二级tab`，不能直接 `_curTab=二级tab`（会 subs[二级tab]=nil 报错）

## 聊天频道勋章渲染（区别于装扮面板）
聊天里显示发言人的官职/巅峰服勋章图标，走独立链路，**不经过装扮面板 tab/列表逻辑**：
```
c_chat_world(officialMedal,officialLv)
  → chat/chatMessage.lua clsSrvMsg:getUserOfficialMedal() [缓存优先]
  → chat/chatLibrary.lua  if officialMedal>0 and officialLv>0
  → UI_FUNCLIB.setComOfficialMedal(com,kind,lv)   // s6 已改名 setComOfficialAndChampionMedal
  → DATA_DRESSUP_CONF.getOfficialMedalIcon [or getChampionMedalIcon]  // DressUpConfig 表
  → string.format(OFFICIAL_CNT_ICON_FMT,icon) → setUrl
```
- 显隐条件：`officialMedal>0 and officialLv>0` 两者都满足才渲染
- icon 查不到 → `setUrl(nil)` 不显示（不报错，静默）

### 两个 ChampionMedal 数据源（勿混淆！）
| 数据源 | 位置 | 用途 |
|--------|------|------|
| `DressUpConfig.ChampionMedal` | autocode/DressUp/DressUpConfig.lua | **聊天图标**：getChampionMedalIcon 按 Kind+Level 查 Icon |
| `Act1093.ChampionMedal` | autocode/ActReward/Act1093.lua | **装扮面板列表**：DATA_ACTIVITY_1093.GetContent 给巅峰服勋章 tab |

### 两套渲染路径对照
| 路径 | 配置来源 | 取图标 |
|------|----------|--------|
| 聊天频道 | DressUpConfig(OfficialMedal/ChampionMedal sheet) | getOfficialMedalIcon 按 Kind+Level |
| 装扮库面板 dressUpLibrary | Costume.lua(PicName) | 直接读 PicName(getOfficialMedalIcon 被注释) |

→ 同一勋章可能面板正常、聊天不显示，先查哪条路径漏了配置。

## 关键文件
| 角色 | 路径 |
|------|------|
| 面板 | `s{N}/panel/DressUp.lua` |
| 数据管理 | `s{N}/module/dressUpDataMgr.lua` |
| 库函数 | `s{N}/panel/dressUpLibrary.lua` |
| 装扮基础表 | `autocode/DressUp/Costume.lua`（adornId→DressType/CanUpLevel/PicNameLevel）|
| 装扮类型表 | `autocode/DressUp/Mgr.lua`（getAdornType/getAdornInfoById）|
| FGUI 包 | Costume 包 → `.claude/fgui_hierarchy/Costume.md` |

## 常见踩坑
- **跳转二级tab三个坑**：① `_wdSubTab` 被 initPanel 默认值覆盖（用 `or` 保留）② `_curTab` 不能直接设二级tab（NOT_TAB + 不在 subs 顶层）③ initPanel 设 Tab 控制器要用 `_wdSubTab` 对应的 WDCtrlTab ctrl，不能用父tab的 subConf.ctrl（否则显示错二级tab的内容）
- **officialLv 越界**：服务端可能返回超阶值。面板列表 `math.min(level, #listData)`(DressUp.lua updateAdornContentPanel)；聊天图标 getChampionMedalIcon 已加 `if level>#tbl then level=#tbl end`(DressUpConfig.lua)。getOfficialMedalIcon(荣绶5阶)同源未加(项目决策)。**按 level 精确 `==` 查表的函数都要 clamp；范围匹配(`>=`)的天然健壮**
- **Lua 全局变量**：赋值漏 `local` 不报错但变全局，残留污染。99% 加 local
- **getOfficialMedalIcon 只查 OfficialMedal 一张表**：DressUpConfig 里 OfficialMedal(Kind=22001官职) 和 ChampionMedal(Kind=22003巅峰服) 是两张独立 sheet，按 Kind 查勋章 Icon 时别漏 ChampionMedal。s6 已加 getChampionMedalIcon + 调用方 `or` fallback(函数改名 setComOfficialAndChampionMedal)，s1~s5/s7~s9/s1001 未修

## 相关会话
- [dressup_2026-08-12_champion_medal_22003.md](../sessions/dressup_2026-08-12_champion_medal_22003.md) — 新增巅峰服勋章22003显示 + 跳转两bug修复(_wdSubTab覆盖/Tab控制器设错) + level越界math.min保护
- [dressup_2026-08-12_chat_medal_champion.md](../sessions/dressup_2026-08-12_chat_medal_champion.md) — 聊天频道22003不显示:getOfficialMedalIcon漏查ChampionMedal表+调用方fallback修复(仅s6)+两套渲染路径/两个ChampionMedal数据源辨析
- [dressup_2026-08-13_champion_medal_icon_level_clamp.md](../sessions/dressup_2026-08-13_champion_medal_icon_level_clamp.md) — getChampionMedalIcon加level clamp(#tbl)防officialLv>3聊天图标查不到 + 按level查表函数越界排查方法论
