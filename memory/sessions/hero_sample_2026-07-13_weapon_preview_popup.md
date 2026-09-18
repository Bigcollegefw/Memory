---
project: hero_sample
date: 2026-07-13
seasons: s1~s1001 通用
description: HeroSample 点击专武 n49 弹出 ComSkillTips 预览弹窗——参考 WarMail comWeaponNew touch 模式和 showSkillTips 定位模板
related_projects:
  - project_hero_sample
related_sessions:
  - herosample_2026-07-02_skill_detail_popup
  - hero_sample_2026-07-12_weapon_icon_wrong_api
---

# HeroSample (s1~s1001 通用) - 专武预览弹窗

## 本次任务

HeroSample 面板点击 n49 (ComWeaponNew) → 复用 n105 (ComSkillTips) 弹出专武预览：名称 + Lv.1 + 技能描述。静态预览，无宝石。

## 改动文件

| 操作 | 文件路径 | 函数 | 说明 |
|------|----------|------|------|
| 修改 | `s1/panel/heroSample/HeroSample.lua` | `updateWeapon` | 末尾加 `setTouchUpFunc` 绑定 `showWeaponTips` |
| 新增 | `s1/panel/heroSample/HeroSample.lua` | `showWeaponTips` | 专武弹窗方法，镜像 `showSkillTips` |

## 关键决策

### 复用 n105 而非新建组件

- **选了**: 复用 `n105` (ComSkillTips)，与 `showSkillTips` 共享同一个弹窗
- **原因**: 两者互斥（不会同时点击技能和专武），无需额外 FGUI 组件；WarMail 也是同一模式
- **参考**: `warMailLibrary.lua:4375-4436` — comWeaponNew touch → `getSkillDetail()` 复用

### 静态预览 Lv.1 + 无宝石

- **选了**: 等级固定 Lv.1、jewelSetNum=0、attk=0
- **原因**: HeroSample 是展示面板，无实时英雄数据；专武 SpLevel 已固定为 0
- **数据源**: `blueprintInfo.AttriSp` → `UI_FUNCLIB.getFullSkillDes(skillType, 1, nil, nil, nil)`

### 锚点 Y=0 而非 h/2

- **选了**: 沿用 `showSkillTips` 的 `y = 0`（top-left 锚点）
- **原因**: 避免 `getHeight()` 依赖导致 Y 漂移（前次调试结论）

## 可复用模式

### showXxxTips 模板

```lua
function clsPanel:showWeaponTips(weapon, heroType)
    local skillDetail = self:getWidgetChild("n105")
    if not skillDetail then return end

    -- 1. 数据获取
    local blueprintInfo = DATA_BASE_WEAPON.getBlueprintInfoByHeroType(heroType)
    if not blueprintInfo then return end
    local heroRarity = DATA_HERO_BASE.getHeroRarity(heroType)

    -- 2. 填充 n105
    skillDetail:getWidgetChild("n6"):setTextById(blueprintInfo.Name)
    skillDetail:getWidgetChild("n7"):setTextById(33015, 1)              -- Lv.1
    skillDetail:getWidgetChild("n8"):setText(...)

    -- 3. 控制器
    skillDetail:setControllerIndex("skillStrength", heroRarity == 1 and 1 or 0)
    skillDetail:setControllerIndex("skilltype", 1)                      -- 被动
    skillDetail:setControllerIndex("jewelSetNum", 0)
    skillDetail:setControllerIndex("attk", 0)

    -- 4. 定位（top-left 锚点 + 边界修正）
    skillDetail:getWidgetChild("GroupWeaponTips"):ensureBoundsCorrect()
    local offset = 0
    local lpos = weapon:localToGlobal(Vector2(offset, offset))
    local pos = self:globalToLocal(Vector2(lpos[1], lpos[2]))
    -- ... 边界修正 ...
    self:setControllerIndex("skillsdetail", 1)
    skillDetail:setXY(lastX, lastY)
    self:setControllerIndex("rangeTouch", 1)
end
```

### n105 ComSkillTips 控制器速查

| 控制器 | 值 | 含义 |
|--------|----|------|
| `skillStrength` | 0=紫, 1=橙 | 边框颜色 |
| `skilltype` | 0=主动, 1=被动, 2=追击, 3=指挥, 4=普攻 | 技能类型标签 |
| `jewelSetNum` | 0/1/2 | 宝石槽激活数 |
| `attk` | 0=不是, 1=是 | 是否普攻 |

## 调用链

```
updateWeapon(heroType)
  └─ weapon:setTouchUpFunc → showWeaponTips(weapon, heroType)
                                ├─ DATA_BASE_WEAPON.getBlueprintInfoByHeroType → blueprintInfo
                                ├─ blueprintInfo.Name → n6 (专武名)
                                ├─ blueprintInfo.AttriSp → getFullSkillDes → n8 (描述)
                                ├─ 定位（top-left 锚点 + 边界修正）
                                └─ skillsdetail=1 + rangeTouch=1 → 显示
```

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `s1/panel/heroSample/HeroSample.lua` |
| 技能弹窗参照 | `s1/panel/heroSample/HeroSample.lua` → `showSkillTips` (L290-330) |
| WarMail 武器预览 | `s1/module/warMailLibrary.lua` → comWeaponNew touch (L4375-4436) |
| 专武数据 | `autocode/HeroWeaponBase.lua` → `getBlueprintInfoByHeroType` (L2805) |
| FGUI 层级 | `.claude/fgui_hierarchy/HeroSample.md` → `supz1n` / n49 `k2qw4` / n105 `oaqu1q` |
