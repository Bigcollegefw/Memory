---
project: herosample
date: 2026-07-02
seasons: s1~s1001 通用
description: 参考 WarMail ComOneByOneNew 的 ComSkillTips 弹出模式，在 HeroSample listSkill 中实现点击技能图标弹出技能描述浮窗
related_projects:
  - project_hero_sample
  - project_ui_panel_pattern
  - project_hero
---

# HeroSample (s1~s1001 通用) - 技能描述弹窗 ComSkillTips 实现

## 本次任务

在 HeroSample 面板的 `listSkill` 中，点击 ComSkillItem 的技能图标 → 弹出 ComSkillTips 浮窗显示技能名称/等级/描述 → 点击关闭。实现参考 WarMail 包的 ComOneByOneNew 技能图标点击 → ComSkillTips 弹出模式。

## 参考源: WarMail ComOneByOneNew

**核心文件**: `s1/module/warMailLibrary.lua` → `setSkillIcon()` (L3482-3566)

WarMail 的完整模式:
```
ComOneByOneNew 列表项渲染
  → warMailLibrary.setSkillIcon(skillIcon, params)
    → skillIcon:setTouchUpFunc → 填充 ComSkillTips → 屏幕边界定位 → 显示
    → rangeTouch 遮罩点击 → 关闭
```

WarMail 的 ComSkillTips 是**动态创建**的 (`FGUI_HELPER.createObject("WarMail", "ComSkillTips")`)，通过 `panel:getSkillDetail()` 懒加载管理生命周期。

## HeroSample 实现

### FGUI 条件

HeroSample 面板 (`supz1n`) 已预置:
- **`n105`** = ComSkillTips 组件 (`oaqu1q`)，已放在面板中
- **`skillsdetail`** 控制器 = `[隐藏=0, 显示=1]`，控制 n105 显隐
- **`listSkill`** → item: `ComSkillItem` (`mdwog`)，内含 `comSkill` 子组件

ComSkillTips 子节点（与 WarMail 的 ComSkillTips 完全相同）:
| 子节点 | 用途 |
|--------|------|
| `n6` | 技能名称 |
| `n7` | 等级 (Lv.1) |
| `n8` | 技能描述 |
| `GroupWeaponTips` | 武器 Tips 容器 (需 `ensureBoundsCorrect()`) |
| `Jewel1`/`Jewel2` | 宝石槽 |

ComSkillTips 控制器:
| 控制器 | 值 | 说明 |
|--------|----|------|
| `skillStrength` | 0=紫阶, 1=橙阶 | `heroRarity == 1 and 1 or 0` |
| `skilltype` | 0=主动, 1=被动, 2=追击, 3=指挥, 4=普攻 | `slotIdx == 1 and 0 or 1` |
| `jewelSetNum` | 0,1,2 | HeroSample 无宝石，固定 0 |
| `attk` | 0=不是, 1=是 | HeroSample 固定 0 |

### 与 WarMail 的关键差异

| | WarMail | HeroSample |
|---|---|---|
| ComSkillTips 来源 | `FGUI_HELPER.createObject` 动态创建 | `n105` 预置在面板中 |
| 显示/隐藏 | `setVisible()` + `rangeTouch` 控制器 | `skillsdetail` 控制器 |
| 关闭方式 | 点击 `rangeTouch` 全屏遮罩 | 点击 `n105` 自身 |
| 面板引用 | `params.mainPanel` | `self` (面板即 clsPanel) |

### 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | `s1/panel/heroSample/HeroSample.lua` | `updateSkillList` 添加 touch 绑定 + 新增 `showSkillTips` 方法 |

### 代码结构

```lua
-- 1. updateSkillList 中绑定 touch (L266-271)
local comSkill = skillIcon:getWidgetChild("comSkill")
comSkill:setTouchUpFunc(function(context)
    context:StopPropagation()
    self:showSkillTips(comSkill, skType, slotIdx, heroRarity)
end)

-- 2. 新增 showSkillTips 方法 (L275-322)
function clsPanel:showSkillTips(skillIcon, skillType, slotIdx, heroRarity)
    local skillDetail = self:getWidgetChild("n105")
    -- 填充 n6/n7/n8
    -- 设置 skillStrength/skilltype/jewelSetNum/attk 控制器
    -- 屏幕边界自适应定位
    -- skillsdetail=1 显示
    -- n105:setTouchUpFunc → skillsdetail=0 关闭
end
```

## 可复用模式

### ComSkillTips 弹出定位算法

```
① 锚点: skillIcon 左侧偏移 + 垂直居中 → 转面板坐标
   x = skillIcon:getX() + offx   (offx = -10)
   y = skillIcon:getY() + height/2
   panelPos = localToGlobal → globalToLocal

② 初始定位: 弹窗左上角 = 锚点
   lastX = panelPos[1], lastY = panelPos[2]

③ 边界修正:
   底部超出 → lastY = Screen.height - detailHeight
   左侧超出 → lastX = detailWidth
```

微调方法: 在 `skillDetail:setXY(lastX, lastY)` 之前加减偏移量。

### 在不同面板中复用的条件

1. FGUI 面板中预置 ComSkillTips 组件（或动态创建）
2. 面板有显隐控制器（如 `skillsdetail`）或直接用 `setVisible()`
3. 调用 `ensureBoundsCorrect()` 后再取宽高
4. `context:StopPropagation()` 阻止事件冒泡

### UI_FUNCLIB.setSkillIcon 的 touch 覆盖安全性

`UI_FUNCLIB.setSkillIcon` 只在 `params.showSkillTips=true` 时设置 touch handler。不传该参数时不会设置，可以安全地在外部追加 `setTouchUpFunc`。

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `s1/panel/heroSample/HeroSample.lua` |
| 参考模板 | `s1/module/warMailLibrary.lua` → `setSkillIcon()` (L3482-3566) |
| WarMail 面板 | `s1/panel/warMail/WarMailMainNew.lua` → `getSkillDetail()` (L798) |
| FGUI 层级 | `.claude/fgui_hierarchy/HeroSample.md` → HeroSample `supz1n`, ComSkillTips `oaqu1q` |
| UI 工具库 | `s1/module/uifunclib.lua` → `setSkillIcon()` (L1515) |

## 后续工作

- [x] 在客户端验证: 点击技能图标 → 弹窗显示 → 点击关闭 → 切换英雄后弹窗正常更新
- [x] Y 轴漂移修复: 锚点 `h/2` → `0` 去掉 getHeight 依赖 → [herosample_2026-07-06_skill_tips_y_drift.md](herosample_2026-07-06_skill_tips_y_drift.md)
