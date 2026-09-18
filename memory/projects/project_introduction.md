---
project: introduction
seasons: s1~s1001 通用（大部分跨赛季通用，具体差异见 session）
---

# 攻略 Introduction

## 核心文件

| 角色 | 路径 | 说明 |
|------|------|------|
| 配表 | `autocode/Introduction.lua` | 攻略数据表，含屏蔽逻辑函数 |
| 面板 | `s*/panel/introduction/Introduction.lua` | 攻略主面板（三级列表渲染） |
| 辅助类 | `s*/panel/introduction/IntroHelper.lua` | 二级 tab 过滤/解锁逻辑 |
| 主入口 | `s*/panel/introduction/IntroMain.lua` | 攻略主界面入口 |
| 弹窗 | `s*/panel/introduction/IntroductionWindow.lua` | 攻略弹窗 |
| 阵法推荐 | `s*/panel/introduction/ArrayAdv.lua` | 阵法推荐页 |

## 三级列表结构

```
一级 tab (firstTbl)     → listFirstTab   (ButtonTabArray)
  └ 二级 tab (secTbl)   → listSecondTab  (ButtonTabArray3)
       └ 三级 intro 页  → listThirdTab   (ButtonTabArray2)
            └ showPage → GameSettings/listContent (分页内容)
```

## 屏蔽/过滤机制

### 配表字段（autocode/Introduction.lua）
| 字段 | 含义 | 示例 |
|------|------|------|
| `SeasonShield` | 正屏蔽：列出的赛季屏蔽 | `SeasonShield = {1,2,3}` |
| `ReverseShield` | 反屏蔽：列出的赛季可见，其余屏蔽 | `ReverseShield = {1}` |

### 过滤函数（autocode/Introduction.lua）
| 函数 | 过滤对象 | 行号 |
|------|----------|------|
| `isFirstTitleShielded(info)` | 一级 tab | 4683 |
| `isSecShielded(secIdx)` | 二级 tab | 4657 |
| `isIntroShielded(introId)` | 三级 intro 页 | 4670 |

### 解锁过滤（IntroHelper.lua）
- `getUnlockSecTbl(firstIdx)` 负责二级 tab 的屏蔽 + 解锁组合过滤
- `isFirstTblUnlock(firstIdx)` 判断一级 tab 是否有可用的二级 tab（无可用二级 tab 则一级也隐藏）

### 渲染过滤（Introduction.lua）
- `getIntroList(info)` 在渲染三级 intro 列表前过滤 `isIntroShielded`

## 技术栈
- FGUI 列表组件 + 池化（removeItemsToPool / addItemFromPool）
- PACKAGE.getItemUrl 加载 FGUI 组件
- LANGUAGE.getStringById 多语言

## 相关会话
- [introduction_2026-07-15_sample_shield.md](../sessions/introduction_2026-07-15_sample_shield.md) — s1 拜师承名二级 tab 增加 isOpenSample 服务器屏蔽
