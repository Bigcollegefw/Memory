# 场景实体点击菜单 scene_menu (s1~s10 通用机制)

> 点击场景实体（部曲/资源地/NPC/敌寇）后弹出的操作按钮菜单体系。核心：**两套菜单链路**（TroopMenu vs clsMenu）+ OrderMenu 配置表 + 三条按钮组装路径。

## 架构总览

```
点击实体
├── 部曲 force → onWorldSceneClick (force.lua) ──自组 btnConfTbl[1]/[2]──→ TroopMenu 面板
├── NPC 实体 → onFightClick (baseForce.lua:908) ──默认组装+args 定制──→ createMenu + TroopMenu 双挂
└── clsMenu 用户 (blackForce onNormalClick / resGround 等) ──自组 btnConfTbl──→ createMenu (menu.lua clsMenu)
```

## 两套菜单链路（改按钮顺序前必分清）

| | TroopMenu（部曲底下小按钮） | clsMenu（右侧竖排菜单） |
|---|---|---|
| 创建 | `PANEL.create(nil, "TROOP_MENU", {btnConfTbl=...})` | `self:createMenu(nil, pos, btnConfTbl, ...)` |
| 实现 | `s8/panel/TroopMenu.lua` | `s8/module/sceneUI/menu.lua` |
| **顺序规则** | **无排序，纯代码插入顺序**（switchBtnConfTbl 按数组索引摆 down1..down3） | **BTN_SORT_RANK 排序**（menu.lua:1127；不在表=0 排最前；sortBtn=false 按插入序） |
| 分层 | btnConfTbl[1]=up / [2]=down / [3]=out | 单列表 |

- BTN_SORT_RANK 用 `FUNCLIB.genEnumTable`（funclib.lua:776）按表中位置生成递增 rank，`AddButton` 里升序排
- **坑**: menu.lua 排序表管不到 TroopMenu——两套互不相通，改错地方无效

## 按钮生成链

`genBtnConf(id)`（sceneUtils.lua，实体 base.lua:genBtnConf 转发）→ `copyWorldMenuConfig(id)`（autocode/OrderMenu.lua:3590）→ 返回 `{textId=BtnLabel, iconName=BtnIcon, extInfo={configId=id}}`

编组按钮专用: `tryGenGroupFocusBtnConf(btnConfTbl, entity, cbFunc, params)`（sceneUtils.lua:894）— 生成 id=170 按钮带 5 个编组子按钮（187+groupId），`params.pos` 插入位置在 clsMenu 排序下不生效。

## 攻击/集火/编组进攻按钮 id（const.lua）

| id | 常量 | 用途 |
|---|---|---|
| 133 | ORDER_MENU_FORCE_ATT | 攻击（选中部曲） |
| 143 | ORDER_MENU_FORCE_FOCUS_ATT | 集火（圆形, TroopMenu） |
| 146 | ORDER_MENU_FORCE_FOCUS_ATT_RECT | 集火（矩形, clsMenu） |
| 170 | ORDER_MENU_FORCE_GROUPFOCUS_ATT | 编组进攻（clsMenu） |
| 174 | ORDER_MENU_FORCE_GROUPFOCUS_FATT | 编组进攻（TroopMenu） |

## 编组进攻按钮出现条件（两道，缺一不可）
1. 调用方启用：force.lua 直接调 tryAddBtnGroupFocusAttack / onFightClick 传 `args.groupAttFunc` / clsMenu 实体调 tryGenGroupFocusBtnConf
2. `TROOP_SELECT_MGR` 编组选择非空（各生成函数开头 `isAllGroupSelectionEmpty() → return`）

## 实体分类速查（s8）
- 传 groupAttFunc（有编组按钮）: blackForce 黑山军、act1022 worldBoss/bossGuard、cityforce、jungleforce、act1015 naaForce、act1021 tradeMonster
- 不传（只有攻击+集火）: resgrdforce 资源地敌寇（groupAttFunc 被注释）、crow 敌寇
- 实体普遍双态: 战斗态 `isShowFightIcon()` 走 onFightClick（底下按钮），非战斗态走 onNormalClick（右侧 clsMenu），两套顺序规则不同要分别确认

## 神兽点击菜单与头顶 StateTips 状态牌 (s2~s10, 2026-10-14)

**神兽不走通用双态(onFightClick/onNormalClick)，走自己的 `onClick`**（godBeast.lua:1170）按关系分两支：己盟=`btnConfTblUnion[1]上/[2]下`分层 → clsMenu + TROOP_MENU 双挂（menu:addCenterContainer）；敌方=平铺攻击/编组/集火 → clsMenu + GOD_BEAST_INFO(addInfoPanel)。城主神兽 cityBoss.lua:645 是独立简化菜单。

**头顶常驻状态牌是另一套并存 UI**（WORLD_UI_2D 世界空间，非点击菜单）——都显示"通灵中"，排查必须分清：
- **SceneCityBoss/StateTips(pbt5p)**：神兽专属，ctrl `type`[通灵中,召回中,强制召回]，godBeast.lua:504/585 + cityBoss.lua:377/434 创建
- **SceneUI/StateTips(j0fz1w9znsg)**：通用建筑牌 21 态，camp/fence/wildBox 等共用
- **SceneUI/vi/StateTips(c4rb1w9zonq)**：vi 分支拷贝

**三胞胎 labelState/txtTime 子节点 id 相同**（n18_j0fz/n19_j0fz）→ 运行时 GameObject 名反查法：grep id 命中全部宿主，但前缀只指出生地，确认"真正在用的"要交叉比对节点名/坐标/控制器。

**改 FGUI 前先确认玩家看到的是哪块**（Unity 点选→GameObject 名反查），不要只从 Lua 写入路径正推——本次先改了 SceneTroops n74（点击菜单内状态行），实际病灶是头顶 StateTips。

**已知**：SceneCityBoss/StateTips labelState/txtTime autoSize=Both，泰文下撑框重叠（10-14 导出仍 Both，UI 侧修中）；TroopMenu 状态行通灵/召回分支不走秒（只 setText 一次），头顶牌走 createCountDownTimer——两处倒计时行为不同。

## clsMenu 的 FGUI 三件套与按钮下提示条 (2026-10-15, s1~s10 通用)

### FGUI 三件套（按钮菜单本体）

| 层 | FGUI | 代码 |
|----|------|------|
| 菜单壳 | **外城=Menu/BuildInfo，内城=SceneUIInner/MenuBase**（`isWild()` 分流），外再套 Common/SubNode 挂菜单层 | menu.lua:40-56 |
| 按钮容器 | 壳内 GList **`listButton`**（HOUSE 型走 `comBtn/listBtn`）——按钮是列表项，动态填 | menu.lua:1368 getBtnList |
| 按钮条模板 | **SceneUICommonRes/ComOutside03**（内外城共用，名字带 Outside 但内城同走），内含 `btn`(title 文案) + `kind`/`unable` 控制器 | menu.lua:1011 createButtonUnit |

AddButton 流程(menu.lua:1376)：排序(sortBtn，内城资源地=false 按插入序) → `list:removeItemsToPool()` → 逐条 createButtonUnit + addItem → `list:resizeToFit(#按钮数)`。

### 按钮下的提示条（"建设军屯"下面那行小字）

**不是按钮自带，是同一 listButton 里紧跟按钮 `addItemFromPool` 的独立提示 item**，由按钮 conf 的 `extInfo` 字段驱动（createButtonUnit 尾部解析，menu.lua:1032-1100）：

| extInfo 字段 | 提示条组件 | 用途 |
|--------------|-----------|------|
| `jobInfo` | **Menu/ComClassics** | 典籍技能类：军屯/投毒/强化/加固（resGround tryAddJobBtns L918 塞） |
| `campInfo` | Menu/ComTips | 扎营点数/回复倒计时 |
| `tips` 等 | Menu/ComTips / ComTipsBM / ComTipsAtk | 黑山、攻击类提示 |

ComClassics(Menu.md:560) 260×21 小条，`kind` 7 态：0 精力消耗(groupCost: txtPower+txtPowerCost) / 1 冷却倒计时(groupCD: txtCDTime+每秒timer) / 2 已设军屯·4 投毒·5 强化·6 加固(groupTips 单行，Text 齿轮切文案) / 3 剩余采集次数(groupCJ)。

**给 OrderMenu 按钮加小条的现成模式**：conf.extInfo 塞数据 + createButtonUnit 加解析分支 + addItemFromPool 提示组件（照 `jobInfo → tryAddJobExtItems(menu.lua:940)` 抄）。

## 相关会话
- [scene_menu_2026-08-24_troop_btn_order.md](../sessions/scene_menu_2026-08-24_troop_btn_order.md) — 三按钮顺序调整（集火最右）+ 两套菜单链路辨析 + 实体现状表 (仅 s8)
- [scene_menu_2026-10-14_godbeast_menu_statetips.md](../sessions/scene_menu_2026-10-14_godbeast_menu_statetips.md) — 神兽 onClick 双分支菜单链路 + StateTips 三胞胎辨析(头顶牌 WORLD_UI_2D 体系) + 子节点id反查法 + 改错组件教训(泰文溢出) (s2~s10)
