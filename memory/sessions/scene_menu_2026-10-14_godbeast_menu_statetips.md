---
project: scene_menu
date: 2026-10-14
seasons: 神兽实体 s2~s10 通用(s1 无 godBeast 目录)；本次排查在 s9
description: 神兽点击菜单双分支链路 + 头顶 StateTips 状态牌体系辨析 + 泰文溢出定位（先改错组件后用子节点id反查纠偏）
related_projects:
  - project_scene_menu
  - project_fgui_package
---

# 神兽点击菜单与头顶状态牌 (s2~s10, 排查在 s9) - StateTips 三胞胎辨析

## 本次任务
定位"大地图选中神兽后的按钮逻辑与 UI"和"通灵中倒计时"的 UI 宿主；排查泰文状态词撑框重叠。结论：点击菜单走 TroopMenu/clsMenu 双套，通灵倒计时常驻头顶牌是 **SceneCityBoss/StateTips**（与 SceneUI/StateTips 通用牌同名不同物），第一次改错到 SceneTroops 的 n74，后用子节点 id 反查纠正。**本次无 Lua 代码改动，纯链路排查**。

## 神兽点击菜单链路（godBeast.lua:1170-1309 clsForce:onClick）

神兽**不走**通用双态（onFightClick/onNormalClick），是自己的 `onClick`（含 `GOD_BEAST_CONTROL_MGR.selectGodBeast` 选中管理 + 协程组装菜单）：

| 分支 | 条件 | 按钮组 | UI 宿主 |
|------|------|--------|--------|
| 己方联盟 | `isRelationSelfUnion()` | 分层 `btnConfTblUnion[1]上排/[2]下排`：分享/驻守撤离警戒(s_req_godbeast_caution)/技能×2(genBtnConfSkill 换皮 SceneUI/ButtonSkill)/取消技能(s_gb_break_active_skill)/警戒详情/召回/换指挥 | 双挂：`self:createMenu`(clsMenu) + `PANEL.create TROOP_MENU`后 `menu:addCenterContainer(panel)`；TroopMenu 侧 updateGodBeastState/SkillCd/SkillPlay/SkillEndTime 四个神兽专用刷新 |
| 敌方/友方 | `isRelationEnemy/isRelationSide` | 平铺：攻击(CHOOSE_TROOP→SCENE.tryAttackGodBeast)/编组进攻(tryGenGroupFocusBtnConf id=170)/集火矩形 | `self:createMenu` + `PANEL.create GOD_BEAST_INFO`(SceneCityBoss/BossInfo) → `menu:addInfoPanel` |

面板注册：TROOP_MENU=SceneUI/SceneTroops、GOD_BEAST_INFO=SceneCityBoss/BossInfo、GOD_BEAST_CAUTION_DETAIL=TroopsGroup/TroopDetailBeast、GOD_BEAST_LEADER_CHANGE=SceneUI/ComChangeDriver（s9 Conf.lua:833,1141,1146,1147）。

**城主神兽 cityBoss.lua:645 是独立简化菜单**（攻击+产出详情，只走 createMenu 不挂 TROOP_MENU），改神兽按钮别混进去。

## StateTips 三胞胎（本次核心发现）

**头顶常驻状态牌走 WORLD_UI_2D 世界空间 UI，与点击菜单是两套并存的 UI**——都显示"通灵中"，排查时必须分清看的哪个：

| 组件 | id | 控制器 | 用途 | 创建方 |
|------|----|--------|------|--------|
| **SceneCityBoss/StateTips** | `pbt5p` | `type`[通灵中,召回中,强制召回] | **神兽专属头顶牌**（本次病灶） | godBeast.lua:504,585 + cityBoss.lua:377,434 `WORLD_UI_2D.create("SceneCityBoss","StateTips")` |
| SceneUI/StateTips | `j0fz1w9znsg` | `State`[保护中,建造中,…21态] | **通用建筑状态牌**：camp/fence/wildBox/crossbow/blackBuild/dypass 等共用 | 各实体 `WORLD_UI_2D.create("SceneUI","StateTips")` |
| SceneUI/vi/StateTips | `c4rb1w9zonq` | 同上(vi 分支拷贝) | 越南语分支版本，UI 已实验 autoSize=Shrink wh=117 | SceneUI 包 _branches=['vi','en'] 分支机制 |

**三者的 labelState/txtTime 子节点 id 相同**（n18_j0fz/n19_j0fz，跨包复制保留出生 id；progressTime=n23_ibda 前缀又是更老的出生地）。

## WORLD_UI_2D 头顶牌模式（godBeast.lua:499-517 updateCallInfo 可复用）

```lua
local icon = WORLD_UI_2D.create("SceneCityBoss", "StateTips")
self:getUINode():addChild(icon)                  -- 挂实体 UI 节点随实体走
icon:addUpdateMask(CONST.VIS_IGNORE_MASK.HIDE_BY_DRAG)
icon:setHideByViewPercent(CONST.SCENE_UI_VIS_PERC)
icon:setAlwaysInVisible(self._menu and true or false)  -- 点开菜单时藏牌防重叠
local com = icon:getCom()
com:setControllerIndex("type", 0)                -- 0通灵/1召回/2强制召回
com:getWidgetChild("txtTime")                    -- 倒计时标签
```

## 运行时节点反查法（本次纠偏的关键方法）

Unity 场景 GameObject 名 = FGUI 子节点 id（如 `n18_j0fz`）。id 前缀=节点出生地组件（非宿主）→ grep id 一次命中原始+所有拷贝：`grep -rn "n18_j0fz" .claude/fgui_hierarchy/` 命中三处。**前缀只保证找到出生地（j0fz→SceneUI/StateTips），确认"真正在用的"要交叉比对节点名/坐标/控制器**（本次实际是 SceneCityBoss 版，靠 labelState xy=-74,79 对上）。

## 改错组件教训

第一次按"TroopMenu updateGodBeastState 写 txtStateTime"把 SceneTroops 的 n74/txtStateTime 当成病灶改了 Shrink+加宽——那是**点击菜单内状态行**（真实存在但不是玩家看到的常驻牌）；玩家看到的通灵中是头顶 StateTips。改 FGUI 前先确认"玩家看到的那块 UI"到底是谁（Unity 场景点选 → GameObject 名反查），不要只从 Lua 写入路径正推。

## 注意事项
- **TroopMenu 状态行不走秒**：updateGodBeastState(TroopMenu.lua:335-361) 通灵中/召回中分支只 setText 一次（无 createCountDownTimer，仅"使用中"分支建每秒 timer）——倒计时数字只在重开菜单/协议同步时刷新，已核实行为
- 头顶牌 StateTips 的倒计时走 createCountDownTimer（updateCallInfo 里 timerLabel），与 TroopMenu 行为不同
- 神兽实体目录 s2~s10 均有（s1 无），链路跨赛季同构

## 关联文件
| 角色 | 路径 |
|------|------|
| 神兽基类(点击/头顶牌) | s9/module/scene/entity/godBeast/godBeast.lua (onClick:1170, updateCallInfo:499, 头顶牌创建:504/585) |
| 城主神兽 | s9/module/scene/entity/godBeast/cityBoss.lua (菜单:645, 头顶牌:377/434) |
| 点击菜单面板 | s9/panel/TroopMenu.lua (updateGodBeastState:335, createButtonUnit:162) |
| 头顶牌组件 | SceneCityBoss 包 StateTips(pbt5p) / SceneUI 包 StateTips(j0fz1w9znsg) |
| 面板注册 | s9/panel/Conf.lua:833,1141,1146,1147 |
| 字段速查 | .claude/fgui_fields.md |

## 已知问题（已核实事实）
- SceneCityBoss/StateTips 的 labelState/txtTime 为 autoSize=Both(fsz=20)：泰文"เข้าทรงอยู่"等长语言下 labelState 从 64 宽撑到 ~224（运行时实测），与右侧 txtTime 重叠。截至 2026-10-14 10:34 导出的包仍为 Both（修复由 UI 侧进行中，vi 分支已实验 Shrink+加宽至 117）
- SceneUI/StateTips（通用建筑牌）labelState 同为 autoSize=Both，长语言下各建筑头顶存在同类隐患；因被大量建筑共用，是否改属 UI/项目决策
