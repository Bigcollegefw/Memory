# 场景实体点击菜单 scene_menu (s1~s9 通用机制, 本次改动仅 s8)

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

## 相关会话
- [scene_menu_2026-08-24_troop_btn_order.md](../sessions/scene_menu_2026-08-24_troop_btn_order.md) — 三按钮顺序调整（集火最右）+ 两套菜单链路辨析 + 实体现状表 (仅 s8)
