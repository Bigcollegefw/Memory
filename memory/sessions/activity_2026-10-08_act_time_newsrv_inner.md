---
project: activity
date: 2026-10-08
seasons: s1~s9, s1001 通用（共享模块，全赛季一份）
description: 内服固定生效 NewSrv 活动排期——getSrvUserSheetName 加 isDev 短路，客户端用 isWinPlatform_Debug / 服务端用 GAME.IS_DEV 对称实现；内服判定体系辨析（彩蛋≠内服）
related_projects:
  - project_activity
  - project_channel_region
  - project_duty_pack
---

# 活动排期表 Act_Time / NewSrv 内服固定生效 (全赛季) - 内服判定与双端对称改造

## 本次任务

需求【S3】【活动时间】内服s3固定生效s3New的活动时间配置：内服跑 s3 时无视 serverId 比较、固定读 `Group99s3New` 排期表。服务端先改（GAME.IS_DEV），客户端对齐补 `PLATFORM.isWinPlatform_Debug()` 分支。

## 机制全景（调用链）

```
各赛季 module/global.lua 注册 DATA_ACT_TIME（lazy，全赛季共用一份 autocode/Act_TimeMod.lua）
  → Act_TimeMod.getDataModule() 调 AreaVersion.getActTimePath()
    → 按 SRV_GROUP_ID 查 ServerAreaGroup 表：4大陆正式/5彩蛋/6周版本/99内服 → 都用 Act_TimeCN
       （7/8台→TW、9/10韩→KR、11/12东南亚→TH、13/14日→JP）
  → Import autocode/Act_Time{CN,TW,...}.lua
  → getSrvUserSheetName(season) 查其 Season sheet：
     [3] = { NewSrv={srvId=33063, sheet="Group99s3New"}, SheetName="Group99s3" }
     serverId > NewSrv.srvId 的新服 → NewSrv.sheet；否则 → SheetName
  → 所有查询函数（getStartActConfTbl/hasStartId/getCurSeasonActConfTbl/getLastOpenedActTbl）都经它
```

客户端确实用本地排期表渲染界面：功碑 SteleMain/StelePopUp/RankPointDetail（getActStartByActId/getCycsByActId）、赛季趋势 SeasonTrendMain:462（getActStartByStartId/getCycsByStartId）——两端分流不一致会显示错位。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 服务端同事改 | `autocode/Act_TimeMod.lua` getSrvUserSheetName | 服务端分支加 `isDev = GAME.IS_DEV`；NewSrv 存在且 isDev → 直接返回 NewSrv.sheet（跳过 serverId 比较） |
| 本人改 | `autocode/Act_TimeMod.lua:42` | 客户端分支加 `isDev = PLATFORM.isWinPlatform_Debug()`，与服务端对称 |

最终形态（getSrvUserSheetName 核心段）：

```lua
local isDev = false
if globalTagTbl and globalTagTbl.isClientG then      -- 客户端
    serverId = FUNCLIB.getServerId()
    isDev = PLATFORM.isWinPlatform_Debug()            -- 客户端内服标志
else                                                  -- 服务端
    serverId = GAME.SERVER_ID
    isDev = GAME.IS_DEV                               -- 服务端内服标志
end
...
if newSrvTbl then
    if isDev then return newSrvTbl.sheet end          -- 内服固定新服表
    if newSrvTbl.srvId < serverId then return newSrvTbl.sheet end
end
return seasonTbl.SheetName
```

## 关键决策

### 客户端"内服"标志选 isWinPlatform_Debug（导师拍板）
- **选了**: `PLATFORM.isWinPlatform_Debug()`（platform.lua:19 = isWinPlatform() and GAME_CONFIG.DEBUG_TAG，即 Windows Player/Editor + Debug 构建）
- **原因**: 导师口径"内服环境都在电脑上跑"；构建级标志、与群组切换无关；qcf11 的"仅内服可使用该指令"守卫（qcf11.lua:24）本来就用它
- **没选**:
  - `groupId == 99`——内服测海外要切群组（qcf11 setArea 改 config.lua 的 PROXY 重启 / 后台切 groupId），运行时值会变，不是"环境"属性
  - `FUNCLIB.isTestEnv()`——那是**彩蛋**开关（ChooseServer.lua regTestTouch：20 秒 30 连击 touchEnterTestSrv + doClientTestVerify → testSrvTag=1），彩蛋=待外放预演环境（周三彩蛋升版→周四维护同步正式），≠内服
  - 服务端下发 isDev 字段——单一事实源最稳，但要动协议，没采用

### 为什么不能直接改表
- Act_TimeCN 是内服(99)/大陆正式(4)/彩蛋(5)/周版本(6) **共用**表，把表里 srvId 改 0 会让正式服老服也切到 Group99s3New——必须在代码按环境特判

### 通用化而非特判 s3
- isDev 短路对**任意赛季任意地区表**生效（只要配了 NewSrv）。全项目 NewSrv 仅两处：CN s3（本需求）+ TW s1（srvId=71028→TWs1New），以后新赛季配 NewSrv 自动继承，无需再改代码

## 可复用模式

### Act_TimeMod 是客户端/服务端共享模块
- `globalTagTbl.isClientG`（客户端 preload.lua:37-38 启动即置 true）区分两端；服务端路径 Import 前缀 `../`
- `GAME.*`（SEASON_ID/SERVER_ID/IS_DEV）是**服务端框架全局表**，客户端全仓库无定义——只能出现在 else 分支，客户端永不执行不报错；反之客户端用 FUNCLIB/PLATFORM（base/global.lua:45/80 注册）
- 双端对称改共享文件的范式：一个语义两个来源（isDev：客户端 isWinPlatform_Debug / 服务端 GAME.IS_DEV）
- Act_TimeMod.lua **无 --autogen-begin 标记**，是手写逻辑模块，不会被导表覆盖（对比 Act_TimeCN.lua 是纯导表会覆盖）

### 内服判定辨析表（客户端所有现成信号）
| 信号 | 本质 | 能否当内服判定 |
|---|---|---|
| `PLATFORM.isWinPlatform_Debug()` | Win+DEBUG_TAG 构建级 | ✅ 本次定案口径 |
| `groupId == 99` | 当前所选服的群组 | ❌ 内服切群组就变 |
| `FUNCLIB.isTestEnv()` | 彩蛋开关（testSrvTag/TEST_SERVER_FIRST） | ❌ 彩蛋=待外放，≠内服 |
| `isWinPlatform_Formal()` | Win+非Debug | 是它的反集 |
| `GAME.IS_DEV` | 服务端专属 | 客户端不可用 |

### 服务器列表文件名与后台的对应（getDownloadUrl，serverInfo.lua:189）
- `isTestEnv()` → `game_config_debug` = **彩蛋**（大陆正式后台管理）
- `isAuditPkg()` → `game_config_version` = 送审
- 有渠道 → `game_config_rastar` = 大陆正式
- **else 兜底 → `game_config_test` = 内服**（cdjz-ht 后台，无渠道无彩蛋非送审的直连默认）

## 注意事项

- NewSrv 比较方向是 `NewSrv.srvId < serverId`（严格大于阈值才算新服）
- `getLastOpenedActTbl` 是服务端专用函数（直接用 GAME.SEASON_ID），客户端别调
- AreaVersion 的 ServerAreaGroup 每个地区条目都带 ActTimePath 字段，加新地区表要在 AreaVersion 配映射

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `autocode/Act_TimeMod.lua`（getSrvUserSheetName） |
| 数据表 | `autocode/Act_TimeCN.lua`（Season sheet，NewSrv≈9453 行）/ `Act_TimeTW.lua:7` |
| 地区映射 | `autocode/AreaVersion.lua`（ServerAreaGroup [99]=内服，getActTimePath） |
| 内服标志 | `base/module/platform.lua:19`（isWinPlatform_Debug） |
| 模块注册 | 各赛季 `module/global.lua`（DATA_ACT_TIME）+ `base/global.lua:80`（PLATFORM） |
| 客户端消费方 | `s*/panel/stele/SteleMain|StelePopUp|RankPointDetail.lua`、`s*/panel/seasonTrend/SeasonTrendMain.lua` |

## 已知问题（已核实，中性记录）

- Win+DEBUG_TAG 构建若连**正式服**：客户端强制读 NewSrv sheet，而正式服务端按 serverId 判定，排期显示与实际开启错位。"内服都在电脑上开发"口径下该组合不出现，未做处理。
