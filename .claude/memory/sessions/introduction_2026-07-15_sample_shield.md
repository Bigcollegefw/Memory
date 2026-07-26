---
project: introduction
date: 2026-07-15
seasons: 仅 s1
description: 攻略"拜师承名"二级 tab 增加 isOpenSample 服务器 ID 屏蔽
related_projects:
  - project_hero_sample
---

# 攻略 Introduction (仅 s1) - 拜师承名 isOpenSample 屏蔽

## 本次任务
在 s1 攻略面板中，当 `COMMON_MNUM.isOpenSample(serverId)` 返回 false 时，隐藏"拜师承名"二级 tab（secIdx=96）。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | `s1/panel/introduction/IntroHelper.lua:25` | `getUnlockSecTbl()` 中追加 `secIdx ~= 96 or isOpenSample` 条件 |

## 关键决策
### 屏蔽放在 IntroHelper 而非 Introduction.lua
- **选了**: `IntroHelper.lua:getUnlockSecTbl()` 中的 `isSecShielded` 判断处追加
- **原因**: 所有二级 tab 的过滤逻辑集中在此函数，沿着已有 `isSecShielded` 条件追加，调用方无需感知
- **没选**: 在 `Introduction.lua:updateSecList()` 拿到列表后再过滤（增加调用方负担，逻辑分散）

### 配表不支持服务器 ID 屏蔽，只能走客户端代码
- autocode `Introduction.lua` 中只有 `SeasonShield`（正屏蔽）和 `ReverseShield`（反屏蔽），均只判断赛季
- 不存在 `ServerShield` 字段
- s5/s6 已有类似模式：`setContentItemInfo()` 中用 `COMMON_MNUM.isNewDisscuss()` 做服务器 ID 判断

### 只改 s1
- 用户明确指定只改 s1
- s1001 和其他赛季的 Introduction 不受影响

## 可复用模式
### 攻略面板的二级 tab 过滤（完整调用链）
1. `Introduction.lua:initFirstList()` → 遍历一级 tab，绑定点击 → 调 `updateSecList(idx)`
2. `updateSecList()` → 调 `self._introHelper:getUnlockSecTbl(firstIdx)` 获取可显示的二级 tab 列表
3. `IntroHelper.lua:getUnlockSecTbl()` → 遍历二级 tab，经 `isSecShielded` + unlock 判断过滤
4. 返回列表 → `Introduction.lua` 用 `listSecondTab` 渲染 FGUI 二级 tab 按钮

### 攻略面板的三个过滤层级
| 层级 | 函数 | 位置 |
|------|------|------|
| 一级 tab | `isFirstTitleShielded(info)` | autocode/Introduction.lua:4683 |
| 二级 tab | `isSecShielded(secIdx)` | autocode/Introduction.lua:4657 |
| 三级 intro 页面 | `isIntroShielded(introId)` | autocode/Introduction.lua:4670 |

### 攻略 autocode 配表两种屏蔽字段
- `SeasonShield = {1,2,3}` → 列出的赛季**屏蔽**（正屏蔽）
- `ReverseShield = {1}` → 列出的赛季**可见**（反屏蔽），其余赛季屏蔽
- "拜师承名"(ID 96) 本身已有 `ReverseShield = {1}`，即仅赛季1可见

### isOpenSample 函数
- 定义: `s1/common/module/magic_num.lua:31`
- 服务器 4001-4376 和 71000 返回 false，其余返回 true
- 加载为全局模块 `COMMON_MNUM`，通过 `s1/module/global.lua` 注册

## 注意事项
- `COMMON_MNUM` 是全局模块，无需 require/import，直接使用
- `FUNCLIB.getServerId()` 获取当前服务器 ID
- 如果后续 isOpenSample 的屏蔽服务器范围变化，只需改 `magic_num.lua` 中的 `isOpenSample` 函数

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | `s1/panel/introduction/IntroHelper.lua` |
| 调用方 | `s1/panel/introduction/Introduction.lua` |
| 配表 | `autocode/Introduction.lua` |
| isOpenSample 定义 | `s1/common/module/magic_num.lua` |
| 模块注册 | `s1/module/global.lua` |
