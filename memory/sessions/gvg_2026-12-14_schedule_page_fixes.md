---
project: gvg
date: 2026-12-14
seasons: 仅 s5
description: 赛程页(GVGSchedulePage)排障与修复：赛区行 gearIcon 默认图覆盖原理、积分赛未匹配误显轮空与虚拟列表战力残留、淘汰赛空结构体判空/slotState=3/待开战真实时间/胜败者组晋级名额卡固定 state=5
related_projects:
  - project_gvg
  - project_fgui_package
---

# 跨服GVG联赛 (仅 s5) - 赛程页排障与修复

## 本次任务
排查并修复 GVG 局外赛程页（积分赛 + 淘汰赛）的多项显示异常：定位赛区行 `GVGAreaMatchRow` 未开战却显胜负图的 FGUI/多语言覆盖原理，并修复 `GVGSchedulePage.lua` 中积分赛未匹配轮空误判、虚拟列表战力复用残留、淘汰赛空结构体判空、双方未定占位字露出、待开战假时间以及胜/败者组晋级名额卡状态。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `Assets/StreamingAssets/script/s5/panel/gvg/GVGSchedulePage.lua` | 新增 `getValidTeam`/`calcSlotState`；修 `getOwnRowState` 未匹配状态与 `renderPointRow` 战力清空；适配 `GVGBracketMatchCard` 新增 `slotState=3`/`state=5`；`state=1` 写真实开赛时间；胜/败者组晋级名额卡统一走 `renderQuadCard` |

## 问题排查与改动详情

### 1. 赛区赛程行 `GVGAreaMatchRow` 未开战却显左胜右败（纯排查，交策划改 UI）
- **现象**：`c_gvg_req_score_schedule` 返回 `status=1 (WAIT)`、`winnerId=""`，Lua 正确设 `state=1`（待开战）、`result=0`（无结果），但画面左右露出艺术字“胜 / 败”；而在 FGUI 编辑器里切 `result=0` 表现正常。
- **根因**：
  1. 画面上显示的不是旧文本 `txtWinner/txtWinner2`（它们挂了 `gearDisplay:state[3]` 已隐藏），而是图片 loader `n2/n3`。
  2. `n2/n3` **未配置 `gearDisplay`**，原企图靠 `<gearIcon controller="result" pages="1,2" ... default=""/>` 在 `result=0` 时置空隐藏。
  3. 组件保存时 `result` 停在 `selected="1"`，多语言自动标注工具（`<autogen-end>`）生成 `customData` 时把 `gearIcon` 第 3 段 `defaultIcon` 填成了当前 `url`（`ui/arena/icon_sheng.png` / `ui/arena/icon_bai.png`）。
  4. **编辑器 vs 运行时差异**：FGUI 编辑器只认标准 `<gearIcon>`、不解析 `customData`；游戏运行时 `fguiHelper.lua:translateGearIcon` 解析 `customData` 第 3 段并调 `gearIcon:SetDefaultValue(resPath)`，把 `GearIcon._default` 从 `""` 覆盖为胜/败图。切 `result=0` 时 `GearIcon.Apply()` 在 `_storage` 查不到 `"0"`，回退取被覆写的 `_default`。
- **处理**：不在代码侧兜底，等待策划在 `GVGAreaMatchRow.xml` 中为 `n2/n3` 补 `<gearDisplay controller="result" pages="1,2"/>`。

### 2. 积分赛我方赛程 `GVGPointRow`：未进行轮次显“本轮轮空” + 滑动后更多行残留战力
- **轮空误判**：`listOwnRounds` 固定渲染全部轮次，服务端 `c_gvg_req_my_schedule` 每轮下发一条记录，未匹配轮次 `status=0 (NONE)`、`team1/team2` 都是空结构体。原 `getOwnRowState` 对 `not entry` 返回 `round < curRound and 9 or 6`（轮空获胜 / 轮空待开始），导致未匹配轮显示“本轮轮空”；真正轮空是 `status == MATCH_STATUS.BYE` 的记录。
  - **改动**：`getOwnRowState`（`GVGSchedulePage.lua:245-248`）`if not entry then return 0 end`（`0=待匹配`），并在 BYE 分支后补 `status == MATCH_STATUS.NONE` 返回 `0`。
  - **⚠️ 同步回归（2026-12-15 修复）**：轮空记录（`status=4`）的 `team1/team2` **同样是两个空结构体、不带本队 teamId**（真实回包：第 4 轮 `status=4, winnerId="", teamId=""`）。`buildOwnRoundMap` 原先只靠 `teamId == myTeamId` 识别本队记录，轮空记录被整条丢弃 → `entry == nil` → 改完后显示“待匹配”。修法：`bMine or (not team1 and not team2)`——两队都无效的占位记录按协议语义归入本队赛程，再由 `getOwnRowState` 按 `status` 区分：`BYE` → `round < curRound and 9 or 6`（轮空获胜 / 轮空待开始），`NONE` → `0`（待匹配）。同时把 `oppTeam` 的 `A and B or C` 写法改成显式 `if`（`team2` 为 nil 时 and-or 会回落成本队）。
- **战力残留**：`listOwnRounds` 是虚拟列表，`GVGPointRow` 的 `txtOpponentPower` 仅有 `gearColor`、无 `gearDisplay`。原 `renderPointRow` 只在 `if oppTeam then` 设战力、无 `else`，滚动复用滚出屏幕的旧行时把旧对手战力原样带到无对手行（实测第 4 轮战力 `828062` 复用残留到第 7 轮）。
  - **改动**：`renderPointRow`（`GVGSchedulePage.lua:558-565`）补 `else item:getWidgetChild("txtOpponentPower"):setText("") end`。

### 3. 淘汰赛 `GVGBracketMatchCard`：空结构体判空 + `slotState=3` + `state=1` 真实时间
- **空结构体坑**：协议 `c_gvg_req_final_schedule` 的 `team1/team2` 是嵌套 struct `gvg_team_info`，未匹配时服务端下发的是空结构体（`teamId=""`, `name=""`, `flagId=0`, `status=0 (NONE)`），并非 `nil`。Lua 中空表为 truthy，导致：
  1. `getBracketCardState` 未拦 `MATCH_STATUS.NONE` 且把空 `team2` 当有队，落到末尾返回 `1`（待开战），露出 XML 模板假时间 `待开战 12.21 21:21`。
  2. `renderBracketCard` 把空队当已确定，`slotState=0` 且写入 `team.name`（`""`），卡片队名全空白。
- **最新 UI 改动（`GVGBracketMatchCard.xml`，已同步至客户端 `GVGLeagueTeam_fui.bytes`）**：
  - `slotState`：`0=双方已定, 1=上方待定, 2=下方待定, 3=双方未定(pageId="6")`
  - `state`：`0=待匹配, 1=待开战, 2=进行中, 3=已结束, 4=轮空, 5=已晋级(pageId="5")`
- **改动**：
  - 新增 `getValidTeam(team)`（`team and team.teamId and team.teamId ~= ""`），统一替换全文件 `getMatchWinnerTeam`、`buildOwnRoundMap`、`getAbsentAttendance`、`getAreaRowState`、`getBracketCardState`、`renderAreaRow`、`renderBracketCard`、`renderFinalsCard`、`renderQuadCard` 的判空。
  - `getBracketCardState` / `getAreaRowState` 补 `status == MATCH_STATUS.NONE or not getValidTeam(match.team1) or not getValidTeam(match.team2)` → `0`（待匹配）；`renderFinalsCard` 将 `MATCH_STATUS.NONE` 归入 `cardState = 2`（待开始）。
  - 新增 `calcSlotState(team1, team2)`，双方无队返回 `3`。
  - `renderBracketCard` 与 `renderQuadCard` 设完 `slotState` 后对 `txtTeam0/txtTeam1` 无条件赋值：有队写 `team.name or ""`，无队写 `LANGUAGE.getStringById(2687)`（“虚位以待”），既防占位文案 `16129`（“我的战队名称”）露出、又防多语言未重跑 `customData` 及池复用残留。
  - `renderBracketCard` 在 `state == 1` 时用 `LANGUAGE.getStringById(11719)`（“待开战”）+ `os.date("%m.%d %H:%M", match.startTime)` 写入 `txtStatus`（`startTime <= 0` 时仅写“待开战”）。

### 4. 胜/败者组晋级四强名额卡（`comFinal` / `comTeam0`）统一走 `renderQuadCard` 且固定 `state = 5`
- **双败 14 场结构核对**（以真实 `c_gvg_req_final_schedule` 回包为准）：
  - `bracketType=1 (WINNER)`：`round=1`（4 场，8→4）、`round=2`（2 场，4→2，两胜者进四强）、`round=3`（1 场，即四强页 `wFinal` 胜者组半决赛）。
  - `bracketType=2 (LOSER)`：`round=2`（败者组第 1 轮，2 场）、`round=3`（败者组第 2 轮，2 场，两胜者进四强）、`round=4`（1 场，四强页 `lSemi`）、`round=5`（1 场，季军赛 `third`）。
  - `bracketType=3 (FINAL)`：`round=6`（1 场，总决赛 `championship`）。
- **改动**：
  - 胜者组页右列 `comFinal` 与败者组页右列 `comTeam0` 语义相同，均展示晋级四强的 2 个名额（`round=3` 的胜负在四强决赛页 `comFinals0` 展示）。
  - `buildKnockoutData` 计算 `winners.quads`（优先 `winners.final.team1/2`，回退 `winners.r2[1/2]` 胜者）与 `losers.quads`（优先 `finals.lSemi.team1/2`，回退 `losers.r2[1/2]` 胜者）。
  - `refreshBracketSide` 中 `comBracketWinners.comFinal` 改调 `renderQuadCard`；`renderQuadCard` 固定设 `state = 5`（已晋级）、`result = 0`（无胜负标）。

## 关键决策

### 1. `GVGAreaMatchRow` 胜负图残留：交策划改 UI 而非 Lua 兜底
- **选了**：不动 `GVGAreaMatchRow.xml`，也不在 `GVGSchedulePage.lua` 临时 `setVisible`，等策划给 `n2/n3` 补 `gearDisplay`。
- **原因**：根因在 UI 缺少显隐齿轮导致 `customData` 覆盖暴露；补齿轮是根治方案，避免 Lua 和 UI 齿轮抢控可见性。

### 2. 胜/败者组晋级名额卡状态：固定 `state = 5`（已晋级）
- **选了**：`renderQuadCard` 固定设 `state = 5`、`result = 0`，`comBracketWinners.comFinal` 与 `comBracketLosers.comTeam0` 共用 `renderQuadCard`。
- **原因**：两张卡标题分别是“胜者组晋级名额”/“败者组晋级名额”，只展示进入四强的两支队伍，不展示第 3 轮半决赛胜负。
- **没选**：按名额产生情况动态切 `0/5`，或继续让 `comFinal` 走 `renderBracketCard`（否则第 3 轮打完后会把半决赛胜标画到晋级名额卡上）。

### 3. 对阵卡队名双槽无条件由 Lua 赋值
- **选了**：在 `setControllerIndex("slotState", ...)` 后，有队写队名、无队显式写 `LANGUAGE.getStringById(2687)`（“虚位以待”）。
- **原因**：`GVGBracketMatchCard.xml` 新增 `slotState=3 (pageId="6")` 后其 `customData` 尚未重新跑多语言标注工具；Lua 无条件写既保多语言一致，又彻底消除卡片切赛区/对象池复用残留。

## 可复用模式

### 1. 嵌套协议 struct 队伍判空
协议里 `gvg_team_info` 等 struct 字段反序列化后恒为 table（空值表现为 `teamId == ""`），不可直接 `if team then` 判空：
```lua
local function getValidTeam(team)
	if team and team.teamId and team.teamId ~= "" then
		return team
	end
	return nil
end
```

### 2. FGUI「编辑器正常、进游戏异常」排查套路（`customData` 覆盖齿轮默认值）
当某控件在 FGUI 编辑器切控制器正常、进游戏却显示错图/错字时：
1. 查策划工程 XML 中该节点的 `customData`（`gearIcon=` / `gearText=` 的第 3 段默认项）。
2. 对照 `fguiHelper.lua:translateGearIcon` / `translateGearText`：`SetDefaultValue` 会覆盖 XML 标准标签里的 `default=""`。
3. 需要隐藏的图/文节点必须挂 `gearDisplay`，不能只靠 `gearIcon default=""` 隐藏。

## 注意事项
- 虚拟列表 `itemRenderer` 对**没有 `gearDisplay` 保护的文本/图标**必须在无数据分支显式清空（`setText("")` / `setUrl(nil)`），否则滚动复用会把滚出屏幕的旧行数据带到新行。
- FGUI 控制器页 id ≠ 下标：`GVGBracketMatchCard` 的 `slotState` 4 页为 `0,双方已定,1,上方待定,2,下方待定,6,双方未定`，Lua `setControllerIndex("slotState", 3)` 对应 pageId `"6"`。
- 校验运行期 FGUI 产物 `GVGLeagueTeam_fui.bytes` 是否含中文页名时，Windows Git Bash 下 Lua `-e` 传入的中文会按 GBK 编码，需用 UTF-8 字节转义匹配。
- 本次改动已通过本机 Lua 5.1 语法检查 + 真实 CN 语言表与真实空结构体回包逻辑验证，尚未进游戏确认实际渲染表现。

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | `Assets/StreamingAssets/script/s5/panel/gvg/GVGSchedulePage.lua` |
| 状态常量 | `Assets/StreamingAssets/script/s1/common/const.lua`（`GVG_SCHEDULE_STATUS` / `GVG_MATCH_BRACKET_TYPE`） |
| 协议配置 | `Assets/StreamingAssets/script/s5/common/protocol/netpconf.lua`（`c_gvg_req_score_schedule` / `c_gvg_req_my_schedule` / `c_gvg_req_final_schedule`） |
| 多语言齿轮翻译 | `Assets/StreamingAssets/script/base/module/fairyGUI/fguiHelper.lua`（`translateGearIcon` / `translateGearText`） |
| FGUI 运行时齿轮 | `Assets/FairyGUI/Scripts/UI/Gears/GearIcon.cs` |
| FGUI 层级导出 | `.claude/fgui_hierarchy/GVGLeagueTeam.md` |
| 策划 FGUI 工程 XML | `D:\y11\designer\branch\2026_09_24_gvg\FGUIProject\assets\GVGLeagueTeam\`（`GVGAreaMatchRow.xml` / `GVGPointRow.xml` / `Component/GVGBracketMatchCard.xml` / `Component/GVGLosersBracket.xml` / `Component/GVGWinnersBracket.xml`） |

## 已知问题（已核实事实）
- `GVGAreaMatchRow.xml` 中 `n2`/`n3` 未挂 `gearDisplay` 且 `customData` 第 3 段填了默认图路径，在 `result=0` 时运行时仍显示左胜右败图标；同文件 `txtWinner`/`txtWinner2`（`gearDisplay:state[3]`）与 `n2`/`n3` 坐标重叠（`state=3` 时存在叠字）。是否及如何调整由策划在 FGUI 工程处理。
- `GVGBracketMatchCard.xml` 的 `txtStatus` / `txtTeam0` / `txtTeam1` 的 `customData` 尚未包含新加的 `state=5` 与 `slotState=6` 多语言条目（`txtTeam0/1` 已由 Lua 显式写语言 id 2687 覆盖；`txtStatus` 的 `state=5` 中文走 XML 原生“已晋级”，海外语言依赖后续重跑多语言自动标注工具）。
- `getOwnRowState` 在 `entry == nil` 时返回 `0`（待匹配）；`entry` 为轮空记录时按 `round < curRound` 返回 `9`（轮空获胜，写 `+3`）或 `6`（轮空待开始）。服务端轮空与未匹配记录的队伍都是空结构体，二者只靠 `status`（`BYE=4` / `NONE=0`）区分。
- 淘汰赛对阵顺序：服务端下发的胜者组/败者组场次与对阵树连线不一致（胜者组第二轮非 1v2/3v4，败者组第二轮为同类互打）属服务端配对数据问题，客户端对每条 `match` 的 `team1/team2` 原样显示。客户端侧原先 `insertByOrder` 在同轮 `startTime` 全相同时调用 Lua 5.1 不稳定 `table.sort`（4 条同值实测被排成 `[1,3,2,4]`），已于 2026-12-14 改为 `table.insert` 严格保持服务端顺序。
