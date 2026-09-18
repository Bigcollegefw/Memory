---
project: herosample
date: 2026-07-15
seasons: s1~s1001 通用
description: ComSkillTips 弹窗固定高度 vs 动态高度——根因是 FGUI 编辑器中 n8 TextField 的 Auto Size → Height 设置
related_projects:
  - project_hero_sample
  - project_ui_panel_pattern
related_sessions:
  - herosample_2026-07-02_skill_detail_popup
  - herosample_2026-07-06_skill_tips_y_drift
  - hero_sample_2026-07-13_weapon_preview_popup
---

# ComSkillTips (s1~s1001 通用) - 弹窗固定高度 vs 动态高度根因

## 问题

用户发现 WarMail 中的专武弹窗（ComSkillTips）会根据描述文本长度自动调整弹窗高度，完全显示所有文字。但自己面板中的 skillDetail 弹窗高度是固定的，长描述会被裁切或不可见。

## 排查过程

1. 对比了 WarMail [warMailLibrary.lua:3544-3549](Assets/StreamingAssets/script/s1/module/warMailLibrary.lua#L3544-L3549) 和 HeroSample [HeroSample.lua:319-327](Assets/StreamingAssets/script/s1/panel/heroSample/HeroSample.lua#L319-L327) 的定位代码 → **Lua 层逻辑完全一致**，都调用了 `ensureBoundsCorrect()` + 实时读取 `getHeight()`。

2. 对比了 WarMail 包 `ComSkillTips` (`e73fipkfls`) 和 HeroSample 包 `ComSkillTips` (`oaqu1q`) 的 FGUI 层级 → **子节点结构完全相同**（n6/n7/n8/GroupWeaponTips/Jewel1/Jewel2）。

3. 推断差异在 FGUI 编辑器设置，不在 Lua 代码。

## 根因

**n8 TextField 在 FGUI 编辑器中是否勾选了 "Auto Size → Height"（高度自适应）。**

| 设置 | 行为 |
|------|------|
| n8 Auto Size → Height **勾选** | 描述文本长 → n8 变高 → 父容器跟随（如有 Relations/auto-height）→ 弹窗高度动态变化 |
| n8 Auto Size → Height **未勾选** | n8 高度固定 → 文字溢出被裁切 → 弹窗高度不变 |

用户确认：自己用的 ComSkillTips 中 n8 没勾选 Auto Size → Height，所以弹窗高度固定。

## 关键认知

### `ensureBoundsCorrect()` ≠ 自动调整高度

`ensureBoundsCorrect()` 只重新计算包围盒（bounds），让 `getHeight()`/`getWidth()` 返回正确的当前尺寸。它**不会改变**子节点的 Auto Size 行为。

- 如果 n8 没开 Auto Size → `ensureBoundsCorrect()` 之后 `getHeight()` 返回的是固定高度，不会因文本变长而变化
- 如果 n8 开了 Auto Size → setText 后 n8 自动变高 → `ensureBoundsCorrect()` 让父容器感知到新高度 → `getHeight()` 返回动态高度

### 完整动态高度的 FGUI 条件链

```
n8 TextField: Auto Size → Height = ✓
    ↓ (n8 高度变化)
n8 的父 Group/Component: Auto Size → Height = ✓ 或 Relations 链接到 n8.Height
    ↓ (父容器高度跟随)
ComSkillTips 根节点: 高度 = 自动（或 Relations 链完整）
    ↓
Lua getHeight() → 动态值 → 弹窗自适应
```

## 可复用模式

### 排查弹窗动态尺寸问题的步骤

1. 先看 Lua 代码是否实时读取 `getHeight()`/`getWidth()`（而非缓存）
2. 再看 FGUI 编辑器中对应用来显示可变内容的 TextField/RichTextField 的 Auto Size 设置
3. 追溯父容器的 Auto Size/Relations 链是否完整

### FGUI Auto Size 检查清单

| 检查点 | 操作 |
|--------|------|
| 内容文本节点 | 选中 → 右侧面板 → Auto Size → Height 是否勾选 |
| 父容器 | 是否有 Relations 链接到内容节点的高度 |
| 最外层组件 | 是否开启了 Auto Size 或 Relations 能到达 |

## 关联文件

| 角色 | 路径 |
|------|------|
| WarMail 参考 | `s1/module/warMailLibrary.lua` → `setSkillIcon()` (L3544) |
| HeroSample 实例 | `s1/panel/heroSample/HeroSample.lua` → `showSkillTips()` (L319) |
| WarMail ComSkillTips | FGUI `4r0h5g4x` → `e73fipkfls` |
| HeroSample ComSkillTips | FGUI `mq5fpwat` → `oaqu1q` |
| FGUI 层级 | `.claude/fgui_hierarchy/WarMail.md` `.claude/fgui_hierarchy/HeroSample.md` |
