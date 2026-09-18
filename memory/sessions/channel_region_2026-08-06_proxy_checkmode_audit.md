---
project: channel_region
date: 2026-08-06
seasons: s1~s1001 通用
description: 梳理 funclib 屏蔽海外/渠道/地区/送审/版署判断体系全景 + qcf11 GM 面板开关 + 罗哥"按包vs按服"讨论（纯研究，无代码改动）
related_projects:
  - project_fgui_package
---

# 渠道/地区/审核判断体系 (全赛季通用) - 全景梳理 + GM 面板

## 本次任务
用户（新手实习生）选中 `funclib.lua:3147-3165` 的 `isChinaMainLand`/`isRastarAsianProxy`/`isRastarSdkProxy`/`isOverSeaProxy`，要求完整梳理"屏蔽海外"逻辑。后续延伸到 checkMode、qcf11 GM 面板，并就同事罗哥的一个改动提议做了"按包 vs 按服"分析。**纯研究理解，无代码改动。**

## 改动文件
无（纯研究）。

## 研究产出
体系全景已沉淀到 [project_channel_region.md](../projects/project_channel_region.md)，本文件只记本次特有的讨论与 GM 面板细节。

## 关键决策 / 讨论

### 罗哥提议：`isChinaMainLand` 换成 `isRastarProxy() or isNoneProxy()`
- **背景**：某处用 `isChinaMainLand` 区分大陆/海外，罗哥提议换 PROXY 判断（理由：内服常规情况两者结果一样）。
- **结论：不建议换**。两个依据不同——`isChinaMainLand` 看服务器 groupId，PROXY 那俩看包。
- **真值表**（核心弹药）：

  | 场景 | isChinaMainLand(按服) | isRastarProxy() or isNoneProxy()(按包) |
  |---|---|---|
  | 国内包 + 国服（内服常规）| true | true ← 罗哥的观察点，一致 |
  | 国内包 + 海外服 | false | true ← 不一致 |
  | 海外包 + 国服 | true | false ← 不一致 |
  | None包 + 海外服 | false | true ← 不一致 |

- **测试痛点**：内服测海外靠**切群组**（改 groupId）。`isChinaMainLand` 切了就生效；换 PROXY 后切群组无效，要改 config，而 config 改了内服登不上 → 测不了。这正是同事"内服用群组不好测试""config 不能改"的技术根因。
- **判断准则**：原判断若按服务器区分（数值/资源，如技能数值、HeroDetail 选面板）→ 留 `isChinaMainLand`；若按包区分（功能/合规）→ 才换 PROXY。

### 用户需求：屏蔽"大陆外所有地区含台湾"要不要加接口
- **结论：不用**。`isOverSeaProxy()` = userjoy(台湾) + rastarAsianProxy(东南亚/越南/韩国/日本) 已全覆盖。
- **澄清**：userjoy/rastarSea 不是地区，是发行渠道(PROXY)；真地区字段是 AREA。台湾=userjoy，东南亚=rastarSea（见 channelConfig 三级表）。

## qcf11 GM 面板（测试这套逻辑的实际工具）

### "地区相关▼" 子页（`qcf11.lua:554`）
`setArea(proxy, language)` 改 config.lua 的 **PROXY** + 切语言 + 弹"是否重登"→ 重启：
- 内服→`None` / 台湾→`userjoy`(繁中) / 东南亚→`rastarSea`(英) / 越南→`rastarVietnam`(越) / 韩国→`rastarKorea`(韩) / 日本→`rastarJapen`(日)
- ⚠️ `setArea` 改的是 PROXY **不是** AREA → 测 `isOverSeaProxy` 准，测 `getChannelId`（基于 AREA）不准。

### 3 个标记开关（名字像，改的不同）
| 开关 | 行号 | 改什么 | 重启 | 控制 |
|---|---|---|---|---|
| 打开版署标记 | `qcf11.lua:364` | `GAME_CONFIG.AUDIT_PKG` | 否 | `isAuditPkg` |
| 打开送审标记 | `qcf11.lua:494` | 热替换 `FUNCLIB.isCheckMode` 函数 | 否 | `isCheckMode`（hack 快捷）|
| 内服开启/关闭送审 | `qcf11.lua:555/558` | `setCheckMode` 改 `APP_VERSION`(4/9) | 是 | `isCheckMode`（正规）|

- 原理：checkMode 的根是 `APP_VERSION`，4=送审 / 9=正式，`config.lua:13` 默认 9。
- "打开送审标记"= 运行时替换函数（不重启，仅影响 Lua 层）；"内服开启送审"= 改文件 APP_VERSION（重启，接近真实送审包）。

### 修改渠道id（`qcf11.lua:543`）
替换 `getSdkCchId` + 强制 `PROXY="rastar"`，**登录前**切，测安卓子渠道（cchId 185/213 等，见 `isRastarAndroidOfficialPkg`）。

## 注意事项 / 坑
- 登录前 `getServerGroupId` 兜底 99 → `isChinaMainLand` 默认 true。
- 日本按钮拼写 `rastarJapen`（`qcf11.lua:577`）vs `isRastarJapanProxy` 找 `rastarJapan`（`funclib.lua:3138`）对不上 → GM 面板切日本后日本相关屏蔽全失效。**（用户决定不处理，仅作已知现象记录）**
- 切地区要重启，切送审/版署标记可不重启——别搞反。

## 实测流程速查
- **测海外屏蔽**：地区相关→台湾/东南亚等→重启→看 `isOverSeaProxy` 屏蔽生效；切"内服"看不屏蔽。
- **测送审叠加**：切地区后 + 打开送审标记（不重启）→ 看充值/分享/客服隐藏。
- **测版署**：打开版署标记（不重启）→ 看聊天/菜单。

## 关联文件
| 角色 | 路径 |
|---|---|
| 判断函数 | `base/module/funclib.lua`（getServerGroupId 1558 / isAuditPkg 1554 / isCheckMode 2726 / isXxxProxy 3097-3165）|
| 配置 | `base/module/config.lua`（CHANNEL_CONF、APP_VERSION）|
| channelId 表 | `base/module/channelConfig.lua` |
| GM 面板 | `base/module/debug/qcf11.lua` |
| 平台判断 | `base/module/platform.lua` |

## 后续工作
- 无（纯研究，用户未要求改动；日本拼写问题用户明确说不管）。
