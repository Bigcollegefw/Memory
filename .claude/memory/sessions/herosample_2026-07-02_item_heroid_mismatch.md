---
project: herosample
date: 2026-07-02
seasons: s1
description: HeroSample 主公卡道具 HeroId 配置错误导致背包使用跳转错误英雄
related_projects:
  - project_hero_sample
  - project_item
  - project_hero
---

# 拜师系统 (s1) - 主公卡道具 HeroId 错配导致跳转错误

## 本次任务
排查"背包中使用 HeroSample 领取的主公卡技能兵书，跳转 upgrade 页面显示未解锁/数量为 0"的 bug。

## Bug 描述

拜师系统 HeroSample 中领取的主公卡（如赵云 2031）的 HeroSoul 道具（42031），在背包中点击"使用"后跳转到英雄营地，但技能升级页面显示觉醒技能"未解锁"，且消耗材料数量（txtCost2）为 0。

- **影响范围**: 仅主公卡（HeroSample Type1/Type2）相关的 HeroSample 奖励道具有此问题，其他英雄正常
- **触发条件**: 在 HeroSample 中领取主公卡道具奖励 → 背包点击使用

## 根因

**Item 配置表的 `HeroId` 指向了拜将卡而非主公卡**。

### 数据对比

| 配置位置 | 字段/值 |
|----------|---------|
| HeroSample BS_Hero[1001].Type1 | `{HeroType=2031, HeroSoul=42031, HeroSkillChip=72031, HeroSkill=52031}` |
| Item[42031].HeroId | `1002` ❌ (应该是 2031 或至少是 1001) |

HeroSample 说"42031 是拜将卡 1001 的 Type1 主公卡(2031)的 HeroSoul"，但 Item 表写的是 HeroId=1002。

### 完整调用链

```
背包点击"使用" btnUse (ItemBag.lua:1111)
  → DATA_ITEM.getItemByHeroSoulTbl(42031) (ItemBag.lua:1118)
    → GetContent("HeroSoul")[42031].HeroId → 1002 ❌
  → heroType = 1002
  → DATA_CENTER.getHeroInfo(1002) exists → 跳过错误提示
  → PANEL_HERO_CAMP.show(TYPE.MY, {1002, ...}) (ItemBag.lua:1182)
  → HeroCamp:InitFunc(..., 1002, ...)
  → HeroCamp:switchLogicObj(my, 1002, ...)
  → my:init(1002, ...) → slotIdx=nil (heroCamp/my.lua:282)
  → HeroSkillDetail.InitFunc(UPGRADE, 1002, skillType)
  → getHeroInfo() → DATA_CENTER.getHeroInfo(1002) ← 拜将卡数据
  → upgrade:updatePanel() → updateBaseInfo(skillType, nil)
  → updateSpecialSkill(nil) → 显示"未解锁" (upgrade.lua:254)
  → txtCost2 保持初始值 0 (未进入 updateBaseInfo 345+ 行的逻辑)
```

### 为什么不是协议问题

服务端 `c_req_all_hero` 返回数据是正确的，但客户端根本没去查主公卡的数据。
`DATA_CENTER.getHeroInfo(1002)` 返回拜将卡的数据，其 skillInfo 里可能没有觉醒技能 → lv=nil → 未解锁。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 需修复 | `autocode/Item.lua` → Item[42031].HeroId | 从 1002 改为正确的 heroType（2031 或 1001） |
| 需排查 | `autocode/Item.lua` → Item[52031]/[72031] 等 | 检查其他 HeroSample 奖励道具的 HeroId 是否正确 |
| 阅读 | `s1/panel/Item/ItemBag.lua` (L1111-1205) | btnUse 的道具使用分流逻辑 |
| 阅读 | `s1/panel/hero/HeroSkillDetail.lua` (L36-44) | getHeroInfo — UPGRADE 类型走 DATA_CENTER |
| 阅读 | `s1/panel/hero/logic/heroSkillDetail/upgrade.lua` (L233-364) | updateSpecialSkill/updateBaseInfo — 未解锁判定 |
| 阅读 | `s1/panel/hero/logic/heroCamp/my.lua` (L282-321) | my:init — 参数解析和页面跳转 |
| 阅读 | `s1/module/data/dataCenter.lua` (L928-988) | convertHeroInfo/requestHeroData — 协议数据处理 |
| 参考 | `autocode/Season/s1/HeroSample.lua` (L142-143) | BS_Hero 配置 — 主公卡↔拜将卡映射 |
| 参考 | `s1/common/protocol/hero/c_req_all_hero.pto` | 英雄全量数据协议 |
| 参考 | `s1/common/protocol/tbl/hero_base_info.tbl` | hero_base_info 字段定义（含 skillInfo） |

## 关键决策

### Item HeroId 应该指向谁
- **选了**: 指向主公卡 heroType（如 2031），因为用户使用道具时期望看到主公卡的数据
- **原因**: 背包"使用"道具后跳转的 HeroCamp 需要 heroType 来查 DATA_CENTER.getHeroInfo(heroType)，必须和用户实际拥有的英雄匹配
- **备选**: 指向拜将卡 heroType（如 1001），但这会导致 HeroCamp 打开拜将卡数据，技能/属性可能与主公卡不同

## 可复用模式

### 背包道具"使用"的分流逻辑 (ItemBag.lua btnUse)

```
isHeroSkillChip? → HeroCamp(SPECIAL_SKILL_SLOT) 或 WishDrop
isHeroSkill? → HeroCamp(SPECIAL_SKILL_SLOT)
isOptionalBox? → 可选箱面板
BATCH_USE? → 批量使用面板
heroType && getHeroInfo(heroType)? → HeroCamp + (isHeroSoulItem? → DETAIL : canUpHeroSpecSkill? → SKILL : ...)
```

### 道具类型与关联英雄的查询方式

```lua
-- HeroSoul 道具 → 通过 Item.HeroSoul 表的 HeroId
DATA_ITEM.getItemByHeroSoulTbl(itemType)

-- HeroSkill 道具 → 通过 Item.HeroSkill 表的 HeroId
itemBaseInfo = DATA_ITEM.getItemInfoByType(itemType); heroType = itemBaseInfo.HeroId

-- HeroSkillChip 道具 → 通过 Item.HeroSkillChip 表的 HeroId
itemBaseInfo = DATA_ITEM.getItemInfoByType(itemType); heroType = itemBaseInfo.HeroId
```

### HeroSample 主公卡道具 ID 来源

```lua
-- autocode/Season/s1/HeroSample.lua
sampleHeroTbl[1001] = {
    Type1 = {HeroType=2031, HeroSoul=42031, HeroSkillChip=72031, HeroSkill=52031},
    Type2 = {HeroType=2045, HeroSoul=42045, HeroSkillChip=72045, HeroSkill=52045},
}
-- 奖励领取时通过 getSampleHeroItem(sampleHType, key) 取 itemType
```

## 注意事项

- HeroSample 的 `sampleHeroTbl[sampleHType].HeroSoul/HeroSkill/HeroSkillChip` 定义了主公卡专用道具 ID
- 这些道具的 Item 配置中 `HeroId` 必须与 `Type1.HeroType`/`Type2.HeroType` 一致（主公卡 heroType），不能指向拜将卡
- `Kind = 4` 是 HeroSoul 类型，`Kind = 26` 是 HeroSkill 类型，`Kind = 27` 是 HeroSkillChip 类型
- ItemBag 的 btnUse 逻辑中 `getItemByHeroSoulTbl` 查的是 `GetContent("HeroSoul")`，即 Item 表中 Kind=4 的 HeroSoul Sheet
- HeroCamp 的 my:init 参数: `(heroType, inCbFunc, closeCbFunc, isCloseImme, skipGuide, slotIdx, filter)` — 第6个是 slotIdx

## 相关协议

| 协议 | 方向 | 用途 |
|------|------|------|
| `s_req_all_hero` → `c_req_all_hero` | C→S→C | 拉取全量英雄数据（含 skillInfo） |
| `c_sync_hero_base_info` | S→C | 增量同步英雄基础信息 |
| `s_req_hero_sample_info` → `c_req_hero_sample_info` | C→S→C | 拉取拜师系统信息 |
| `s_got_sample_hero_rankrwd` → `c_got_sample_hero_rankrwd` | C→S→C | 领取拜师军衔奖励 |

`hero_base_info` 结构（tbl）: `heroType, grade, star, skillInfo(hero_skill_info0), ...`
`hero_skill_info` 结构: `{skillType: number, level: number, idx: byte}`

## 关联文件

| 角色 | 路径 |
|------|------|
| 道具自动配置 | `autocode/Item.lua` |
| HeroSample 自动配置 | `autocode/Season/s1/HeroSample.lua` |
| 背包面板 | `s1/panel/Item/ItemBag.lua` |
| 英雄营地主面板 | `s1/panel/hero/HeroCamp.lua` |
| 英雄营地 Logic (MY) | `s1/panel/hero/logic/heroCamp/my.lua` |
| 技能详情面板 | `s1/panel/hero/HeroSkillDetail.lua` |
| 技能升级 Logic | `s1/panel/hero/logic/heroSkillDetail/upgrade.lua` |
| 数据中心 | `s1/module/data/dataCenter.lua` |
| 英雄数据管理 | `s1/panel/hero/logic/heroDataMgr.lua` |
| 全量英雄协议 | `s1/common/protocol/hero/c_req_all_hero.pto` |
| 英雄基础信息表 | `s1/common/protocol/tbl/hero_base_info.tbl` |
| 技能信息表 | `s1/common/protocol/tbl/hero_skill_info.tbl` |
| HeroSample 面板 | `s1/panel/heroSample/HeroSample.lua` |

## 后续工作

- [ ] 将 autocode Item 表中所有 HeroSample 相关道具（42031, 52031, 72031 等）的 HeroId 修正为对应的主公卡 heroType
- [ ] 检查其他拜将卡（1002, 1003, ...）对应的道具是否也有同样问题
- [ ] 修复后在客户端验证：领取奖励 → 背包使用 → 正确跳转并显示已解锁状态
