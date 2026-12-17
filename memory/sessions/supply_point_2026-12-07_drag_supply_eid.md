---
project: supply_point
date: 2026-12-07
seasons: s5~s10（同盟补给点机制范围；修复已提交 s5~s10 全部六个赛季）
description: 拖动部队去同盟补给点却走向联盟补给点——根因是拖动派遣表 5 处调 tryFlagAddSoldier 没传 eid（发 INVALID_EID 让服务端默认找），s5~s10 全部补上 eid 已提交；附同盟计策开法、测试矩阵、跨赛季三方合并模拟法
related_projects:
  - project_supply_point
  - project_union
  - project_godbeast
  - project_firebeacon_flag
---

# 补给点 (s5~s10) - 拖动补给不传 eid 导致走错补给点

## 本次任务
Bug【全地区】【S5+】【补给点】同时有联盟补给点和同盟补给点，拖动部队去同盟补给点实际走向联盟补给点。定位根因 → 修复 → 全赛季同步 → 给出测试验证方法。

## 根因
- 协议 `s_flag_add_soldier(flist, eid)` 两参，eid 是补给点实体 id（`s*/common/protocol/netpconf.lua`，fPath `common/protocol/force/s_flag_add_soldier.pto`）
- 统一入口 `SCENE.tryFlagAddSoldier(eids, flagId)`（`s*/module/scene/base.lua`）在 flagId 为 nil 时发 `COMMON_CONST.INVALID_EID`，服务端收到无效 eid 会"默认找一个"（服务端口径：这是非拖动通用补兵的做法，拖动必须传）
- 拖动派遣表 `TROOP_DISPATCH_FUNC[落点实体类型]`（`s*/module/troopDispatch/base.lua`）里 6 处调 `tryFlagAddSoldier`，修复前只有「领地旗·同盟」1 处传了 eid，其余 5 处裸调
- 只有一个补给点时 INVALID_EID 兜底也能选对，所以"同时有联盟 + 同盟补给点"才复现

## 改动文件（全部已提交，2026-12-07 重读核实）
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| Edit×4（5 处） | s9/module/troopDispatch/base.lua | r84258（2026-12-03），先改 s9 验证 |
| Edit×4（5 处） | s10/module/troopDispatch/base.lua | 最后变更 r84365（2026-12-07） |
| 同步 | s5 / s6 / s7 / s8 module/troopDispatch/base.lua | 同一提交 r84260（2026-12-03），文件上无 `svn:mergeinfo` 属性 |

写法约定（与同文件原本就正确的水寨分支、非拖动路径一致）：
- 城池/关隘：落点是中心实体，补给点是它上面的旗子 `flag`（`getEntityByInfo(gx, gz, tarEntity:getSupplyFlagEType())` 拿到）→ 传 `flag:getEntityId()`
- 烽火台 / 战略要地大营：落点本身就是补给旗 → 传 `tarEntity:getEntityId()`

当前各赛季行号（`tryFlagAddSoldier` 调用处）：
| 落点 · 分支 | s5 | s6 | s7 | s8 | s9 | s10 |
|---|---|---|---|---|---|---|
| 城池中心 `ETYPE_CBFOUND` · 本联盟/同盟 | 1242 | 1242 | 1256 | 1255 | 1260 | 1262 |
| 关隘中心 `ETYPE_GBFOUND` · 本联盟/同盟 | 1271 | 1271 | 1285 | 1284 | 1289 | 1291 |
| 领地旗 `ETYPE_FLAG` · 本联盟 | 1365 | 1365 | 1387 | 1389 | 1390 | 1396 |
| 领地旗 `ETYPE_FLAG` · 同盟（原本就对） | 1381 | 1381 | 1403 | 1405 | 1406 | 1412 |
| 要地大营 `ETYPE_CARDINAL_FLAG` · 本联盟 | 1579 | 1579 | 1606 | 1615 | 1657 | 1659 |
| 要地大营 `ETYPE_CARDINAL_FLAG` · 同盟 | 1588 | 1588 | 1615 | 1624 | 1666 | 1668 |
| 水寨攻城大营 `ETYPE_WATER_ATK_CAMP`（仅 s9 有分支，原本就对，传 `getSupplyFlagId()`） | — | — | — | — | 1582 | — |

## 关键决策
### 在调用点补第二参，不改 tryFlagAddSoldier 本身
- **选了**: 5 个调用点各补 eid
- **原因**: `tryFlagAddSoldier` 是共享入口，部队列表通用「补兵」(TroopList btnAddSoldier)、编队页 (TroopGroup)、部队菜单小补兵按钮 (force.lua `ORDER_MENU_GOTO_SUPPLY_FLAG_SMALL`)、选兵面板确认时空兵自动补给 (ChooseTroop)、拖动落空空兵自动补给——这些本来就没有指定目标，必须传 INVALID_EID 让服务端默认找。改入口会误伤它们
- **没选**: 让 tryFlagAddSoldier 自己找最近补给点（拖动落点信息在调用点，入口层拿不到）

### 本联盟分支也补 eid，不只补同盟分支
- **选了**: 本联盟 / 同盟分支全部补
- **原因**: 行为确定，和同文件水寨分支、非拖动路径（气泡/菜单回调都传 `self:getEntityId()`）一致；s5~s8 的 ETYPE_FLAG 本联盟分支和同盟分支原本写法不一致本身就是隐患
- **副作用**: 传了 eid 后 `tryFlagAddSoldier` 多走一次 `checkSupplyFlagValid(flagId)`，只在补给点于 `s_req_force_supply_flag_src` 异步往返期间刚好失效时体现——弹 36820 不发协议，而不是悄悄发 INVALID_EID。正向

### 跨赛季同步：Edit 直改 vs svn merge
- **验证结论**: 不会冲突。5 处及其上下文在 s5~s8 与 s9 改前逐字相同，三方合并按内容对齐，行号差异只是 offset
- **最终**: s5~s8 已提交 r84260，文件无 mergeinfo 属性（用了 `--ignore-ancestry` 或手工同步）
- **建议口径**: 跨赛季目录 cherry-pick 用 `svn merge --ignore-ancestry -c N 源URL 目标文件`，先 `--dry-run`；不加 `--ignore-ancestry` 会在目标文件写 `svn:mergeinfo` 属性

## 可复用模式
### 拖动派遣链路（找"拖到 X 上该干什么"）
点选部队 `setChosenEntity`（填 `_chosenTbl`，`hasTarget()` 才 true）→ 按下 `handleTouchDownMsg`（`_beginDispatch=true`）→ 移动 `handleTouchMoveMsg`（画指引线）→ 松手 `handleTouchUpMsg` → `getEntityByPos` → 场景 `getHitEntitys` 射线拿落点实体 → `doDispatch` 按 `tarEntity:getEntityType()` 查四张表：`TROOP_DISPATCH_FUNC`（普通部队）/ `TANK_DISPATCH_FUNC`（攻城车）/ `GOD_BEAST_DISPATCH_FUNC`（神兽）/ `OTHER_TROOP_FUNC`。文件 `s*/module/troopDispatch/base.lua`

### 补给点判定
`UNION_DATA_MGR.getInst():isSupplyFlag(eid)` 同时认两种：联盟补给点 `_supplyFlagInfo.flagId`、同盟补给点 `_strategySupplyEntity[eid]`（经 `getStrategySupplyFlagInfo` 带剩余时间校验）。判断"某落点是不是补给点"用它，不要自己查表

### 跨赛季三方合并模拟法（全只读，提交前就能跑）
```bash
cd <script根>
T=$(mktemp -d)
svn cat -r BASE s9/module/troopDispatch/base.lua > "$T/base.lua"      # 源文件改前（WC 原始副本，不走网络）
# 三方合并：mine=目标  base=源改前  theirs=源改后；exit 0 干净 / 1 冲突
diff3 -m s5/module/troopDispatch/base.lua "$T/base.lua" s9/module/troopDispatch/base.lua > "$T/m.lua"; echo $?
grep -c -E '^(<<<<<<<|=======|>>>>>>>)' "$T/m.lua"                   # 冲突标记数
# 第二重：SVN 自己的 patch 引擎（在源目录生成相对路径 patch，到目标目录 dry-run）
(cd s9 && svn diff module/troopDispatch/base.lua > "$T/p.patch")
(cd s5 && svn patch --dry-run "$T/p.patch")                          # 全部 applied、无 rejected/fuzz 即可
```
- 注意：内容完全相同的多个 hunk（如城池/关隘两段）svn patch 报的 offset 会互换，只要 applied 的位置对即可，diff3 结果才是准的

### Lua 语法检查
PATH 上有 `lua`（无 `luac`）：`lua -e 'assert(loadfile("路径"))'`，只编译不执行

## 注意事项
### 实体名辨析（代码名 ≠ 游戏名）
- **烽火台眼和普通烽火台是同一实体类型** `ETYPE_FLAG=87`（注释"领地旗子"），脚本 grdFlag.lua；区别只是 `oci.isFirst → _isFirst`（s9 核实）：眼用模型 `fenghuo_002`、名字 69062「烽火台眼」。拖动处理不看 isFirst，两者同一分支。详见 [project_firebeacon_flag](../projects/project_firebeacon_flag.md)
- **枢要之地 = 战略要地**（代码名 vs 显示名）。`ETYPE_CARD_TOWER=180` "枢要之地入口建筑" = 文案"战略要地入口"；`ETYPE_CARDINAL_FLAG=183` "枢要之地烽火台" = **战略要地城池大营**（策划叫法）。cardFlag.lua 和它的拖动处理**仅 s5~s10**（s1~s4、s1001 没有），常量在共享的 s1/common/const.lua 里。规则文案 Language 14.lua:3422：要地内城池不能设补给点、附属两座大营可设"城池大营补给点"、补给数量独立
- 战略要地大营是**最可能的 bug 现场**：它只能挂同盟补给点（Const[22] 战略要地城池大营计策={17}），而同盟分支原本没传 eid

### 同盟补给点计策怎么开（s9/s10 配置一致）
- 计策 **17「连营通辎」** `USTRATEGY_LEAGUE_SUPFLAG`。Stratagem[17]：LastTime 3600（持续 1h）、`Effect.waitTime=1`（准备 1h）、soldierCnt 700000、UseLimit 7、AllianceLimit 1（每阵营 1 张）
- 可设目标：Const[16] 城池 {2,9,17}、[17] 关隘 {2,9,17}、[18] 烽火台 {1,7,10,17}、[22] 要地大营 {17}；Const[19] 策论争锋开服第 9 天 0 点解锁；Const[20] 议政轮次 ≥3 解锁
- **GM 快捷**：F10→联盟相关→联盟计策 输 1（每种计策卡各 1 张）→ 地图点本联盟的城池/关隘/烽火台/要地大营 → 菜单「计策」→ 连营通辎 → 拖进度条满 → 确认。或 F10→联盟相关→s5计策 输 17 →「选择目标」跳回地图再点目标（qcdata.lua 共享，全赛季生效）
- 准备期 1h 跳过条件：目标城池处于开战阶段（文案 38080）。GM「计策持续时间」改的是 LastTime，缩不了 waitTime
- **正常流程**：策论争锋 `UNION_DISCUSS`（UnionDiscuss.lua）选卡阶段轮到本联盟→选「连营通辎」→「选择」→确认→`s_opt_discuss_buff`；生效阶段「使用」→ `USE_CONFIRM_DISCUSS` → 选目标 → 拖条 → `s_use_union_strategy(17, eid, cardIdx)`。入口：联盟面板 `btnStratagem`（UnionMy.lua）/ 主界面右侧 `ButtonUStrategy`（MainRightUp.lua）。GM 辅助：F10→策论争锋▼→替换可选计策 17 / 计策时间改明天
- 同盟补给点只能设在本联盟的目标上（菜单按钮要求 `isRelationSelfUnion`），生效后同盟盟友可用——**测试要用同盟里另一个联盟的号拖**才能复现

### 测试矩阵（已给用户）
| 用例 | 操作 | 预期 |
|---|---|---|
| A/B/C/C' | 拖 1 支 + 多支队到**同盟**补给点所在的城池 / 关隘 / 烽火台 / 要地大营 | 走向同盟补给点（修复前走向联盟） |
| D | 拖到**本联盟**补给点（城池/关隘/烽火台眼/普通烽火台/要地大营各一次） | 仍走向本联盟补给点 |
| E | 点补给点头顶气泡 → 选兵面板 → 确定 | 不回归（非拖动本来就传 eid） |
| F | 部队列表通用「补兵」按钮 | 不回归（服务端默认找） |
- 观察点三层：服务端收包 eid（最直接）/ 临时在 scene/base.lua `s_flag_add_soldier` 上一行 `print("[SupplyDebug] flagId =", flagId)`（测完删）/ 行军线终点 + 兵力上涨 + `isGoingToSupply` + 补给次数扣对池子（`getTodaySupplyCnt` vs `getTodayCardFlagSupplyCnt` 独立）
- 边界：同盟计策到期后再拖到原补给点 → 弹 36820 且部队不动

## 已知差异（已重读代码核实，未处理，是否处理属项目决策）
- s10 水寨攻城大营：waterCamp.lua 有 `getSupplyFlagId` 但**没有 `canUseSupplyFlag`**，拖动处理 `ETYPE_WATER_ATK_CAMP` 无补给分支只 `tryMoveForce`——拖到大营只走过去不补兵。s9 有该分支且传 `getSupplyFlagId()`。s8 水寨无拖动处理键（只有争夺点），`clsWaterCamp:canSetSupplyFlag()` 返回 true；s9 普通水寨 `canSetSupplyFlag()` 返回 false
- 中立关隘 `ETYPE_NEUTRAL_GATE=162`：neutralGateEntityBuild 实现了 `getSupplyFlagEType`（GATE_FLAG）且点击菜单调 `addGoToSupplyFlagBtn`，但所有赛季拖动处理只 `tryMoveForce`。中立关隘能否被联盟占领并设补给点未从代码确认
- `unionDataMgr:getStrategySupplyFlagId()` 有 `-- TODO#strategySupply: get which one?`，存在多个同盟补给点时取遍历到的第一个
- `.claude/MEMORY.md`「烽火台眼 Flag」原链接指向的 project_firebeacon_flag.md 文件不存在（悬空索引），本次按核实事实重建

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s5~s10/module/troopDispatch/base.lua（`TROOP_DISPATCH_FUNC` 表） |
| 补给入口 / 校验 | s*/module/scene/base.lua `tryFlagAddSoldier` / `checkSupplyFlagValid` |
| 补给点数据 | s*/panel/union/unionDataMgr.lua `isSupplyFlag` / `getSupplyFlagId` / `getStrategySupplyFlagInfo` / `getTodaySupplyCnt` / `getTodayCardFlagSupplyCnt` |
| 可挂补给点的实体 | grdFlag.lua（烽火台）、cardFlag.lua（要地大营，s5~s10）、npcBuild/cityEntityBuild.lua、gateBuild/gateEntityBuild.lua、gateBuild/neutralGateEntityBuild.lua、waterCamp.lua（s8+） |
| 非拖动入口 | entity/base.lua `addGoToSupplyFlagBtn`、grdFlag/cardFlag `updateBubbleSupply`、panel/troop/SupplyPointSet.lua、ChooseTroop.lua |
| 计策使用 | panel/union/UseConfirmDiscuss.lua、UseConfirm.lua、UnionMenuTarget.lua |
| 策论争锋 | panel/union/UnionDiscuss.lua、UnionMy.lua btnStratagem、main/MainRightUp.lua ButtonUStrategy |
| 配置 | autocode/Union/sN/UnionStratagem.lua（Stratagem[17] + Const[16~22]） |
| 常量 | s1/common/const.lua：ETYPE_FLAG=87 / CITY_FLAG=105 / GATE_FLAG=106 / CBFOUND=112 / GBFOUND=114 / NEUTRAL_GATE=162 / CARDINAL_FLAG=183 / WATER_ATK_CAMP=216 / USTRATEGY_LEAGUE_SUPFLAG=17 |
| 协议 | s*/common/protocol/netpconf.lua：s_flag_add_soldier(flist, eid)、s_req_force_supply_flag_src、s_req_flag_soldier_info、s_use_union_strategy、s_opt_discuss_buff |
| GM | base/module/debug/qcdata.lua：联盟计策(892) / s5计策(900) / 计策cd·持续·上限(909~923) / 策论争锋▼(4295) |
| 文案 | Language CN 6.lua:4409 战略要地、7.lua:2386 连营通辎、3.lua 38073/38080/38081、3.lua:18048 38999、6.lua:3020 69062 烽火台眼、14.lua:3422 战略要地规则、14.lua:4643 烽火台眼规则 |
