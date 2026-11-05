---
project: channel_region
description: 发行渠道/地区/送审/版署判断体系——funclib 一批 isXxxProxy/isChinaMainLand/isCheckMode/isAuditPkg + channelConfig AREA→PROXY 三级表 + qcf11 GM 面板
---

# 渠道/地区/审核判断体系 (全赛季通用，含 s1001)

> base 层基础设施，跨 s1~s1001 通用。客户端靠几个全局标记判断"当前是什么发行版/地区/服务器/审核状态"，业务代码据此屏蔽或差异化功能（海外屏蔽、送审藏充值、版署改聊天等）。本文件是 L2 通用经验，具体案例见相关会话。

## 三个配置字段（config.lua CHANNEL_CONF，编译时定死）

```lua
CHANNEL_CONF = { AREA = "None", PROXY = "None", PLATFORM = "None" }
```

- **AREA**（地区）：`ChinaMainLand` / `TaiWan` / `Sea` / `Korea` / `None`
- **PROXY**（发行渠道/发行商）：`None` / `rastar`(国内星辉) / `userjoy`(台湾宇峻) / `rastarSea`(东南亚) / `rastarVietnam` / `rastarKorea` / `rastarJapan` / `tencent` / `gf`
- **PLATFORM**（平台）：`android` / `ios` / `pc` / `harmony`

⚠️ PROXY 名字看着像地区（rastarSea/Vietnam/Korea），但本质是**发行渠道**；真正的"地区"字段是 AREA。

## 两套"屏蔽海外"判断体系（核心，别混）

### A. Proxy 体系 —— 包级，看 PROXY，编译定死，运行时不变
原子函数（`funclib.lua:3097-3139`，每个就一行字符串比较）：`isNoneProxy` / `isRastarProxy` / `isUserjoyProxy` / `isRastarSeaProxy` / `isRastarVietnamProxy` / `isRastarKoreaProxy` / `isRastarJapanProxy`

组合函数（`funclib.lua:3141-3165`）：
| 函数 | 组成 | 含义 |
|---|---|---|
| `isRastarAsianProxy` | Sea or Vietnam or Korea or Japan | 亚洲海外 |
| `isRastarSdkProxy` | rastar or Asian | 星辉全家桶（**含国内 rastar**，名字叫 Sdk 但不是海外）|
| `isOverSeaProxy` | userjoy or Asian | **所有海外 = 台湾+东南亚+越南+韩国+日本** |
| `isRastarSeaAllProxy` | Sea or Vietnam | 东南亚+越南 |

### B. Group 体系 —— 服务器级，看 groupId，运行时按登的服变
- `getServerGroupId()` `funclib.lua:1558`：`loginObj:getServerGroupId()`，默认 99
- `GROUP_MAINLAND = {4,5,6,99}`
- `isChinaMainLand()` `funclib.lua:3147`：groupId ∈ {4,5,6,99}

## 审核标记（两套，审核方不同，最容易混）

| 函数 | 数据源 | 级别 | 应对的审核方 | 典型屏蔽 |
|---|---|---|---|---|
| `isCheckMode()` `funclib:2726` = `SERVER_INFO:isCheckMode()` | **APP_VERSION**（4=送审, 9=正式）| 服务器级 | **应用商店**（苹果/谷歌/各国商店）| 充值/分享二维码/客服/礼包/问卷 |
| `isAuditPkg()` `funclib:1554` = `GAME_CONFIG.AUDIT_PKG` | AUDIT_PKG | 包级 | **中国版署**（政府监管）| 聊天敏感词/菜单 |

- checkMode 的根是 `APP_VERSION`：`config.lua:13` 默认 `APP_VERSION=9`（正式），送审包=4。GM 面板"内服开启送审"就是改它。
- 复合：`isRastarVnCheckMode` / `isRastarSeaCheckMode` / `isRastarKoreaCheckMode` = `某渠道 and isCheckMode()`（各国商店审核要求不同，按渠道细分）
- 典型用法 `某渠道 and not isCheckMode()` = "该地区过审后才放开"

## 内服判定（第 6 维度：环境，2026-10 导师定案）

**客户端标准答案：`PLATFORM.isWinPlatform_Debug()`**（platform.lua:19 = isWinPlatform() and GAME_CONFIG.DEBUG_TAG，Windows Player/Editor + Debug 构建）。口径依据："内服环境都在电脑上跑，不在手机上"。

易混信号辨析（都不能用）：
- `groupId == 99`——是"当前所选服的群组"，内服测海外**要切群组**（setArea 改 PROXY / 后台切），运行时会变
- `FUNCLIB.isTestEnv()`（funclib.lua:521）——**彩蛋开关**：选服面板 20 秒 30 连击 touchEnterTestSrv 彩蛋 → testSrvTag=1，fallback GAME_CONFIG.TEST_SERVER_FIRST。彩蛋=待外放预演环境（周三彩蛋升版→周四维护同步正式，见 [[project_duty_pack]]），≠内服。它控制拉 `game_config_debug`（彩蛋服列表）
- 服务器列表文件名（serverInfo.lua:189 getDownloadUrl）：`game_config_debug`=彩蛋 / `game_config_rastar`=正式 / **`game_config_test`=内服（无渠道无彩蛋非送审的 else 兜底）**
- `GAME.IS_DEV`——服务端框架全局表（客户端无定义），服务端的内服标志

## channelId 映射（channelConfig.lua）

三级表 `Tbl[AREA][PROXY][PLATFORM] → {id = CHANNEL_ID.xxx}`（`channelConfig.lua:1-94`）：
- `ChinaMainLand` → rastar / gf
- `TaiWan` → userjoy
- `Sea` → rastarSea / rastarVietnam
- `Korea` → rastarKorea
- `getChannelId()` 在 `channelConfig.lua:100`

## 5 维度总览（判断"要不要屏蔽某功能"的全部依据）

| 维度 | 代表函数 | 数据源 | 级别 | 回答 |
|---|---|---|---|---|
| 渠道 | `isOverSeaProxy`/`isRastarXxxProxy` | PROXY | 包（编译定死）| 哪个发行版 |
| 地区 | channelConfig / AREA | AREA | 包（编译定死）| 大陆/台湾/东南亚/韩国 |
| 服务器 | `isChinaMainLand` | groupId | 服务器（运行时）| 国服还是海外服 |
| 送审 | `isCheckMode` | SERVER_INFO / APP_VERSION | 服务器（运行时）| 是否商店审核期 |
| 版署 | `isAuditPkg` | AUDIT_PKG | 包 | 是否版署审核包 |

前 3 个管"哪个版本/服务器"，后 2 个管"是不是在审核"，常叠加。

## 核心文件

| 角色 | 路径 |
|---|---|
| 判断函数全集 | `base/module/funclib.lua`（getServerGroupId 1558 / isAuditPkg 1554 / isCheckMode 2726 / isXxxProxy 3097-3165）|
| 配置定义 | `base/module/config.lua`（CHANNEL_CONF、APP_VERSION）|
| channelId 三级表 | `base/module/channelConfig.lua` |
| 平台判断（PROXY+PLATFORM 组合）| `base/module/platform.lua` |
| GM 调试面板 | `base/module/debug/qcf11.lua` |

## 高频易混 / 坑

- `isOverSeaProxy`（按包）**≠** `not isChinaMainLand`（按服）：交叉场景（国内包登海外服 / 海外包登国服）结果不同。改"屏蔽海外"需求先想清是按包还是按服。
- `isOverSeaProxy()` 已含台湾(userjoy)+东南亚+越南+韩国+日本 = 大陆外全部，**"屏蔽大陆外含台湾"直接用它，无需加接口**。
- `isRastarSdkProxy` 含国内 rastar，**不是**"海外"。
- `isCheckMode`（商店送审）**≠** `isAuditPkg`（版署），审核方不同。
- **登录前** `getServerGroupId()` 兜底 99 → `isChinaMainLand()` 默认 true，登录流程早期别依赖它做关键判断。
- **内服测海外**靠切群组（改 groupId）；`isOverSeaProxy` 按包，内服(None/rastar)测不了，要切 PROXY（GM 面板"地区相关"）。
- qcf11 GM 面板"地区相关"的 `setArea` 改的是 **PROXY 不是 AREA** → 测 `isOverSeaProxy` 准，测 `getChannelId`（基于 AREA）不准。

## 相关会话
- [channel_region_2026-08-06_proxy_checkmode_audit.md](../sessions/channel_region_2026-08-06_proxy_checkmode_audit.md) — 体系全景 + qcf11 GM 面板开关梳理 + 罗哥"按包vs按服"讨论（纯研究）
- [activity_2026-10-08_act_time_newsrv_inner.md](../sessions/activity_2026-10-08_act_time_newsrv_inner.md) — 内服判定定案 isWinPlatform_Debug + 彩蛋≠内服辨析（主记录在活动模块，双索引）
