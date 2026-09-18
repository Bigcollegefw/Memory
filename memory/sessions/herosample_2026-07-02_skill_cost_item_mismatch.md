---
project: herosample
date: 2026-07-02
seasons: s1
description: 主公卡郭嘉技能6020解锁消耗道具51006与HeroSample发放道具52034 ID不一致，导致背包使用后升级面板消耗显示异常
related_projects:
  - project_hero_sample
  - project_item
  - project_hero
---

# 拜师系统 (s1) - 技能消耗道具ID与HeroSample发放道具不匹配

## 本次任务
排查"背包中使用 HeroSample 主公卡郭嘉(2034)的技能解锁道具 52034，跳转 upgrade 面板后 comWakeSkill.txtCost=0"的 bug。

## Bug 描述

HeroSample BS_Hero[1006]（郭嘉-主公）.Type1 发放 HeroSkill=52034（主公卡 2034 的技能书），但 Skill[6020]（2034 的第4个觉醒技能）.LevelItem[0] 配置的解锁消耗道具是 **51006**（拜将卡 1006 的技能书）。玩家背包有 52034，技能表却查 51006 的持有量 → ownCnt=0。

- **影响范围**: 主公卡郭嘉（可能还有其他 HeroSample 主公卡）
- **根因位置**: `autocode/Skill.lua` → Skill[6020].LevelItem[0] = {[51006] = 1}

## 数据对照

| | 拜将卡 | 主公卡 |
|---|---|---|
| HeroType | **1006** (郭嘉模板) | **2034** (郭嘉主公卡) |
| BS_Hero 配置 | BS_Hero[1006] | BS_Hero[1006].Type1 |
| 技能列表 | Skill={..., 2030} | Skill={6016, 6017, 6018, **6020**} |
| HeroSkill 道具 | Item[**51006**] | Item[**52034**] |
| 道具 Kind | 26 (HeroSkill) | 26 (HeroSkill) |
| 道具 Skillid | 2030 | **6020** |
| 道具 HeroId | 1006 | 2034 |
| Skill LevelItem[0] | — | {[**51006**]=1} ← 配错了! |

**Skill[6020] 要求消耗 51006，但 HeroSample 发的是 52034。两个是不同的道具 ID。**

## 完整调用链（背包使用 → upgrade 面板）

```
① ItemBag:btnUse 点击 item 52034                                   [ItemBag.lua:1147]
  │  isHeroSkill(52034) → true
  │  HeroId = 2034, getHeroInfo(2034) 存在
  └→ PANEL_HERO_CAMP.show(MY, {2034, ..., CONST.SPECIAL_SKILL_SLOT})

② HeroCamp.my:init(2034, ..., slotIdx=4)                           [my.lua:282]
  │  self._slotIdx = 4
  └→ onPanelAniInOver: panel:switchPage(PAGE.SKILL, heroInfo, 4)

③ HeroSkill:InitFunc(heroInfo_2034, 4)                             [HeroSkill.lua:45]
  │  self._skillType = getSkillBySkillIdx(2034, 1) = 6016  ← 先取第1个技能!
  │  switchLogicObj(UPGRADE, 2034, 6016)
  │   └→ upgrade:init(2034, 6016)                                  [upgrade.lua:19]
  │       └→ updatePanel() → updateBaseInfo(6016, lv)              [upgrade.lua:168]
  │           ├ slotIdx=1 ≠ SPECIAL → 走普通技能路径
  │           ├ printtable(skillCostTbl) → {[3220]=8500} ← 这里是 6016 的消耗!
  │           └ txtCost2:setText(8500)
  │
  └→ updatePanel(heroInfo, 4)                                      [HeroSkill.lua:60]
      └→ skill04:callTouchUpFunc()  ← 模拟点击第4槽
          self._skillType = 6020
          updateBaseInfo(6020, nil)                                 [upgrade.lua:347]
           ├ slotIdx = 4 == SPECIAL → updateSpecialSkill(nil)      [upgrade.lua:357]
           │   ├ skillCostTbl = getSkillConstItemTbl(6020, 0) = {[51006]=1}
           │   ├ ownCnt = getItemCntByType(51006) = 0 ← 玩家有52034不是51006
           │   ├ consumeCnt = 1 ← 需要1个51006
           │   └ txtOwn=0, txtCost=1 ← 应该显示1不是0!
           │
           │   ★ 如果 txtCost 也是 0: 说明 lv≠nil(技能已解锁)
           │     → 走 else 分支(305行) → state=1 → 不设置 txtCost → FGUI默认0
           │
           └ RETURN (printtable在376行永不执行)
```

## 关键发现

### 1. printtable 显示 {[3220]=8500} 的原因

`updateBaseInfo` 在 `upgrade:init(2034, 6016)` 时**先以第1个技能(6016)执行了一次**，此时 slotIdx=1 不是觉醒技能，走到了 line 376 的 printtable。后来 `skill04:callTouchUpFunc()` 才切换到技能 6020，但 6020 因为 slotIdx=4 直接进入了 `updateSpecialSkill` 并 return，**6020 永远到不了 printtable 那一行**。

### 2. txtCost vs txtCost2

| 控件 | 位置 | 设置路径 | 何时显示 |
|------|------|---------|---------|
| `txtCost2` | 普通技能升级区 | `updateBaseInfo` line 406 | WakeSkill=0 |
| `txtOwn2` | 普通技能升级区 | `updateBaseInfo` line 405 | WakeSkill=0 |
| `comWakeSkill.txtCost` | 觉醒技能区 | `updateSpecialSkill` line 282 | WakeSkill=1, state=0 |
| `comWakeSkill.txtOwn` | 觉醒技能区 | `updateSpecialSkill` line 281 | WakeSkill=1, state=0 |

觉醒技能走 `updateSpecialSkill` → 用 `comWakeSkill.txtCost`。普通技能走 `updateBaseInfo` → 用 `txtCost2`。**两者是不同的控件。**

### 3. txtCost 显示 0 的两种可能

**情况A — 技能已解锁 (lv≠nil)**:
`updateSpecialSkill` 走 else 分支(305行)，只设置 `com:setControllerIndex("state", 1)` 和星级，**不调 txtCost:setText()** → FGUI 默认值 "0"。

**情况B — 技能未解锁但数据错配**:
`skillCostTbl = {[51006]=1}`, `consumeCnt=1`, txtCost 应显示 1。如果仍看到 0，请确认看的是 `comWakeSkill.txtCost` 而非 `txtCost2`（后者在 WakeSkill=1 时被隐藏）。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 需修复 | `autocode/Skill.lua` → Skill[6020].LevelItem[0] | 从 `{[51006]=1}` 改为 `{[52034]=1}`（或等价修复） |
| 需排查 | `autocode/Skill.lua` → 其他 HeroSample 主公卡技能 | 检查其他主公卡技能的 LevelItem 是否也引用拜将卡道具 |
| 阅读 | `autocode/Item.lua` (L7660-7677, L8938-8955) | Item[51006] vs Item[52034] 对比 |
| 阅读 | `autocode/Skill.lua` (L25244-25254) | Skill[6020] 完整 LevelItem |
| 阅读 | `autocode/Season/s1/HeroSample.lua` (L171-183) | BS_Hero[1006] 主公卡↔拜将卡映射 |
| 阅读 | `s1/panel/hero/logic/heroSkillDetail/upgrade.lua` | updateSpecialSkill (L232-324) + updateBaseInfo (L347-511) |
| 阅读 | `s1/panel/hero/HeroSkill.lua` | InitFunc (L45-77) + updatePanel (L79-185) |
| 阅读 | `s1/panel/hero/logic/heroCamp/my.lua` | my:init (L282-321) slotIdx 参数传递 |
| 阅读 | `s1/panel/Item/ItemBag.lua` (L1147-1156) | isHeroSkill 分支的 HeroCamp 跳转 |

## 关键决策

### Skill LevelItem 配置应引用哪个道具
- **应引用**: 主公卡的 HeroSkill 道具（如 52034），因为 Skill 6020 属于主公卡 2034
- **当前错误引用**: 拜将卡的 HeroSkill 道具（51006，HeroId=1006，Skillid=2030）
- **原因**: HeroSample 发放的是主公卡道具；Skill 6020 由主公卡 2034 拥有

## 可复用模式

### upgrade.lua 的初始化时序陷阱

`HeroSkill:InitFunc` 先用第1个技能(6016)初始化 upgrade logic，再模拟点击目标槽位（skill04）切换到实际技能。这导致 `updateBaseInfo` 至少被调用**两次**：第一次是 6016 的初始化，第二次才是指定技能。**在 updateBaseInfo 内加 debug print 时要注意区分**。

### 觉醒技能 vs 普通技能的代码分叉点

```lua
-- upgrade.lua:357
if slotIdx == CONST.SPECIAL_SKILL_SLOT then
    self:updateSpecialSkill(lv)  -- 觉醒技能 → 独立处理
    return  -- 之后的代码全部跳过！
end
-- 普通技能路径（L360+）
```

### HeroSkill vs HeroSkillChip 的道具分流

```lua
-- ItemBag.lua:1147 heroSkill → HeroCamp(SPECIAL_SKILL_SLOT)
-- ItemBag.lua:1126 heroSkillChip → HeroCamp 或 WishDrop 或 合成
```

### 背包道具"使用"的 HeroType 来源

| 道具 Kind | 查询方式 | HeroId 来源 |
|-----------|----------|-------------|
| HeroSoul (4) | `DATA_ITEM.getItemByHeroSoulTbl()` | Item.HeroSoul Sheet |
| HeroSkill (26) | `DATA_ITEM.getItemInfoByType().HeroId` | Item.HeroSkill Sheet |
| HeroSkillChip (27) | `DATA_ITEM.getItemInfoByType().HeroId` | Item.HeroSkillChip Sheet |

## 注意事项

- HeroSample BS_Hero 的 `Type1.HeroSkill` 是发给玩家的道具 ID，但 Skill 表的 LevelItem 是**独立的配置**，两者需要人工保持一致
- HeroSample BS_Hero[1006] 的 HeroSkill=52034 与 Skill[6020].LevelItem[0]=51006 不一致，**说明配置表没有联动校验机制**
- 类似问题已在 herosample_2026-07-02_item_heroid_mismatch 中出现过（Item[42031].HeroId 指向拜将卡而非主公卡），属于同一类"主公卡↔拜将卡数据错配"
- `getSkillConstItemTbl(skillType, level)` 就是 `skillInfo.LevelItem[level]` 的简单查表，无 fallback 逻辑

## 关联文件

| 角色 | 路径 |
|------|------|
| HeroSample 自动配置 | `autocode/Season/s1/HeroSample.lua` |
| 技能自动配置 | `autocode/Skill.lua` |
| 道具自动配置 | `autocode/Item.lua` |
| 英雄基础配置 | `autocode/HeroBase.lua` |
| 背包面板 | `s1/panel/Item/ItemBag.lua` |
| 英雄营地 Logic (MY) | `s1/panel/hero/logic/heroCamp/my.lua` |
| 技能子面板 | `s1/panel/hero/HeroSkill.lua` |
| 技能升级 Logic | `s1/panel/hero/logic/heroSkillDetail/upgrade.lua` |
| 技能详情面板 | `s1/panel/hero/HeroSkillDetail.lua` |
| HeroSample 面板 | `s1/panel/heroSample/HeroSample.lua` |

## 后续排查: 服务端不回包 (2026-07-02 追加)

### 现象

LevelItem 修复为 `{[52034]=1}` 后，点击 `btnUseChip` 仍无反应。

### 调试过程

```
btnUseChip touch → bEnough=true (confirmed via print)
  → for_caller.s_unlock_awaked_skill(2036) 已发出
  → c_req_up_hero_skill 回调从未触发  ← 服务端没回包
```

### 根因分析

`for_caller.s_unlock_awaked_skill(heroType)` 是协议 1074，只传 heroType，服务端应回 `c_req_up_hero_skill` 或 `c_unlock_awaked_skill`。

- `c_unlock_awaked_skill(heroType, skillType, ret)` 协议定义存在于所有赛季 netpconf，但**全代码库没有任何 Lua 注册监听它**
- `c_req_up_hero_skill` 回调已正常注册（upgrade.lua:31），但从未触发

**最可能原因**: 服务端 `s_unlock_awaked_skill` 只认拜将卡 heroType（如 1001），不认主公卡 heroType（如 2036）。HeroSample 主公卡的觉醒技能解锁服务端不支持。

### 建议验证

1. 用普通英雄测试 `s_unlock_awaked_skill` 是否正常回包
2. 问服务端同学确认协议是否支持 HeroSample 主公卡；回的是 `c_req_up_hero_skill` 还是 `c_unlock_awaked_skill`

## 后续工作

- [x] 修复 `autocode/Skill.lua` 中 Skill[6020].LevelItem[0] 从 {[51006]=1} 改为 {[52034]=1}（已修复）
- [ ] 排查其他 HeroSample 主公卡技能的 LevelItem 配置是否也有同样错配
- [ ] 确认服务端 `s_unlock_awaked_skill` 是否支持主公卡 heroType
- [ ] 修复后在客户端验证：领取 HeroSample 奖励 → 背包使用 52034 → upgrade 面板正确显示消耗
