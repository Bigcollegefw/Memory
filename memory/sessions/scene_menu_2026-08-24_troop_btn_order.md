---
project: scene_menu
date: 2026-08-24
seasons: 仅 s8 改动（机制 s1~s9 同构通用）
description: 部曲/NPC 点击菜单三按钮（攻击/集火/编组进攻）顺序调整：集火永远放最右，编组进攻放中间；辨析 TroopMenu 与 clsMenu 两套菜单链路的顺序规则
related_projects:
  - project_resGround
---

# 场景实体点击菜单 (仅 s8 改动, 机制通用) - 三按钮顺序调整 + 两套菜单链路辨析

## 本次任务
点击敌人部曲后部曲底下三个按钮（攻击/集火/编组进攻），需求改为"集火一直放最右、编组进攻放中间"。定位发现顺序由代码插入顺序决定（非配置表），共 3 处改动点。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `s8/module/scene/entity/baseForce.lua:1000-1008` | `onFightClick` 默认按钮组装：`groupAttFunc`（编组进攻）块移到 `ignoreFocus`（集火）块之前。顺序变为 攻击→编组进攻→集火 |
| 改 | `s8/module/scene/entity/force.lua:2962-2964` | 百战夺锋乱斗营地分支（`isInbrawlCamp` + 敌对阵营）：`tryAddBtnGroupFocusAttack` 移到 `addBtnFocusAttack` 前 |
| 改 | `s8/module/scene/entity/force.lua:2967-2969` | 大地图普通敌对分支（`isRelationEnemy`/`isRelationSide`）：同上对调 |

（改动由用户动手完成，AI 负责定位与验证。三处即全部修改点——整个 force.lua 里这三个 add 函数只在 2962-2969 被调用，`onInnerSceneClick` 不用它们。）

## 关键决策

### 改代码插入顺序，而非改 BTN_SORT_RANK 排序表
- **选了**: 直接对调三处 `table.insert` 调用顺序
- **原因**: 部曲底下菜单走 TroopMenu，**没有排序逻辑**，`BTN_SORT_RANK` 对它无效；插入顺序 = 显示顺序
- **没选**: 改 menu.lua 的 BTN_SORT_RANK（管不到 TroopMenu；且会波及所有 clsMenu 实体的按钮顺序）

### 黑山军右侧菜单不动
- **选了**: `blackForce` 非战斗态的右侧 clsMenu 菜单不改
- **原因**: clsMenu 走 BTN_SORT_RANK 排序，`ORDER_MENU_ATT`(rank 15) < `ORDER_MENU_FORCE_GROUPFOCUS_ATT`(170, rank 18) < `ORDER_MENU_FORCE_FOCUS_ATT_RECT`(146, rank 110+），排序天然就是 攻击→编组→集火（集火最下），已符合需求
- 黑山军两态统一：非战斗态右侧菜单（排序天然如此）+ 战斗态底下小按钮（本次改动）

## 可复用模式

### 两套菜单链路辨析（本次最大收获，改按钮顺序前必分清）
| | TroopMenu（部曲底下小按钮） | clsMenu（右侧竖排菜单，资源地那种） |
|---|---|---|
| 创建 | `PANEL.create(nil, "TROOP_MENU", {btnConfTbl=...})` | `self:createMenu(nil, pos, btnConfTbl, ...)` |
| 实现 | `s8/panel/TroopMenu.lua` | `s8/module/sceneUI/menu.lua` |
| 渲染 | `switchBtnConfTbl`（53 行起）按 `btnConfTbl[layer]` 数组索引摆到 `down1..down3`/`up1..`/`out..` 位置节点 | `AddButton`（1370 行起）按 `BTN_SORT_RANK` 排序后 addItem 到 GList |
| **顺序规则** | **无排序，纯代码插入顺序** | **BTN_SORT_RANK 排序**（menu.lua:1127，`genEnumTable` 按表中位置生成递增 rank；不在表 = rank 0 排最前；`extInfo.sortBtn=false` 可关排序） |
| 分层 | `btnConfTbl[1]`=up 层 `[2]`=down 层 `[3]`=out 层（LAYER_2_NAME） | 单列表 |

### 实体点击 → 菜单的三条组装路径
1. **部曲 force**：`onWorldSceneClick`（force.lua:2704）自组 `btnConfTbl[1]/[2]`，敌对分支调 `addBtnAttack`→`tryAddBtnGroupFocusAttack`→`addBtnFocusAttack`（均为 force.lua local 函数）
2. **NPC 走基类**：`onFightClick`（baseForce.lua:908）默认组装：攻击/集火默认加（`ignoreAtt`/`ignoreFocus` 可关），**编组进攻只有调用方传 `args.groupAttFunc` 才加**（1006 行）；`args.btnConfTbl` 会 merge 进 btnConfTbl[2]；创建 TROOP_MENU + createMenu 双挂
3. **clsMenu 用户**：如 `blackForce:onNormalClick`（blackForce.lua:392）自组 btnConfTbl 直传 createMenu，`tryGenGroupFocusBtnConf`（sceneUtils.lua:894）生成编组按钮（id=170，带 5 个编组子按钮 187+groupId）

### 编组进攻按钮出现的两道条件（缺一不可）
1. 代码层：调用方启用（force.lua 直接调 / onFightClick 传 groupAttFunc / clsMenu 实体调 tryGenGroupFocusBtnConf）
2. 状态层：`TROOP_SELECT_MGR` 编组选择**非空**（三个生成函数开头都有 `isAllGroupSelectionEmpty() → return`）——没框选/编组部队时不显示，这是"集火一直放最右"需求里"一直"的背景

### OrderMenu 相关按钮 id（autocode Outside 表）
| id | 常量（base/module/const.lua） | 含义 |
|---|---|---|
| 133 | ORDER_MENU_FORCE_ATT（302 行） | 攻击（选中部曲） |
| 143 | ORDER_MENU_FORCE_FOCUS_ATT（312 行） | 集火（圆形） |
| 146 | ORDER_MENU_FORCE_FOCUS_ATT_RECT（317 行） | 集火（矩形样式，clsMenu 右侧菜单用） |
| 170 | ORDER_MENU_FORCE_GROUPFOCUS_ATT（342 行） | 编组进攻（clsMenu 用） |
| 174 | ORDER_MENU_FORCE_GROUPFOCUS_FATT（346 行） | 编组进攻（选中部曲，TroopMenu 用） |
| 187+n | FORCE_GROUPFOCUS_SUB_FIRST~FIFTH | 编组 1~5 子按钮 |

`genBtnConf(id)` → sceneUtils.lua:724 → `copyWorldMenuConfig`（autocode/OrderMenu.lua:3590）返回 `{textId, iconName, extInfo={configId=id}}`。

### s8 实体 × 编组按钮现状表
| 实体 | 点击路径 | 编组进攻按钮 |
|---|---|---|
| 部曲 force | onWorldSceneClick | 有（编组非空时） |
| 黑山军 blackForce | 战斗态 onFightClick / 非战斗态 onNormalClick(clsMenu) | 有 |
| 世界Boss/守卫 act1022、城池守军 cityforce、丛林守军 jungleforce、act1015 naaForce、act1021 tradeMonster | onFightClick（传了 groupAttFunc） | 有 |
| **资源地敌寇 resgrdforce** | onFightClick（groupAttFunc 被注释，resgrdforce.lua:134-136） | **无，永远攻击+集火** |
| 敌寇 crow | 非乌巢 onFightClick（没传）；乌巢自定义两按钮 | 无 |

## 注意事项
- **改 TroopMenu 按钮顺序 ≠ 改 BTN_SORT_RANK**：最初差点摸错，menu.lua 排序表只影响 clsMenu
- 黑山军 `onNormalClick` 里 `tryGenGroupFocusBtnConf(..., {pos=2})` 的 pos 插入位置在 clsMenu 排序下不生效（被排序覆盖），插入顺序与排序结果恰好一致所以看不出问题
- 百战夺锋 brawlCamp = Act1101（Activity 表 ActType=1101，Language 137270"百战夺锋"）：`isInbrawlCamp` = `_brawlCampIdx > 0`（部曲加入活动阵营），敌我不走联盟按阵营 campIdx 分（同=RELA_LEAGUE 友/异=RELA_EMENY 敌），营地/营门实体在 `module/scene/entity/activity/act1101/`
- 攻击按钮的菜单 id 有分支：force.lua:2070 `isInbrawlCamp() and ORDER_MENU_BRAWL_FORCE_ATTACK or ORDER_MENU_ATT`（乱斗营地内攻击换 id，按钮文案/样式可能不同）

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | `s8/module/scene/entity/baseForce.lua`（onFightClick） |
| 直接修改 | `s8/module/scene/entity/force.lua`（onWorldSceneClick 敌对分支） |
| 部曲菜单面板 | `s8/panel/TroopMenu.lua`（switchBtnConfTbl 渲染） |
| 面板注册 | `s8/panel/Conf.lua:769`（TROOP_MENU → panel/TroopMenu.lua, SceneUI 包 SceneTroops 组件） |
| 右侧菜单 | `s8/module/sceneUI/menu.lua`（clsMenu/AddButton/BTN_SORT_RANK） |
| 按钮生成 | `s8/module/scene/sceneUtils.lua`（genBtnConf:724 / tryGenGroupFocusBtnConf:894） |
| 按钮配置表 | `autocode/OrderMenu.lua`（Outside sheet + copyWorldMenuConfig:3590） |
| 常量 | `base/module/const.lua:302-346` |
| 排序函数 | `base/module/funclib.lua:776`（genEnumTable：按位置生成 {v=i}） |

## 已知问题（已核实事实）
- 资源地敌寇 resgrdforce 的 `groupAttFunc` 在源码中被注释（resgrdforce.lua:134-136），注释内容为编组攻击守军的 `SCENE.tryAttRsgDef` 调用；该实体因此只显示攻击+集火两按钮，与等级无关。是否放开属项目决策，未处理
