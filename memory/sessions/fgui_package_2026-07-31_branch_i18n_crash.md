---
project: fgui_package
date: 2026-07-31
seasons: 全赛季通用（框架层，s1~s9 + s1001）
description: 换越南/英语打开 Act1003 崩溃排查——根因是 FGUI 包 branch 分支机制下 Activity 包 ButtonHeroName 元件映射断裂；含 FUI bytes 二进制解析定位法
related_projects:
  - project_fgui_package
---

# FGUI 包 branch 多语言分支机制 (全赛季通用) - 换语言崩溃排查

## 本次任务
F10 切换地区为越南/英语后打开 Act1003 活动面板报 `NullReferenceException`，大陆/韩国/泰语/日语正常。排查根因，定位到具体元件。**纯研究 + bytes 解析，无 Lua 代码改动。**

## 现象
- 切越南或英语打开 Act1003 → C# `NullReferenceException` at `GComponent.cs:1414`
- Lua 侧报错帧：`subComPanel.lua:5 __init__` → `Template.lua:14 fetchFguiObj` → `fguiHelper.lua:17 createObject("Act1003","ComRankTaskMain")`
- 大陆(中文)/韩国/泰语/日语 正常

## 根因（一句话）
FGUI 包的 **branch（分支）多语言机制**下，Act1003 依赖的 **Activity 包** 里 `ButtonHeroName` 元件的分支映射断裂：en→资源 id `avxgl3o`、vi→`avxgl3q` 都不在 Activity 包内 → `getBranch()` 返回 null → `ConstructFromResource` 时 `contentItem.translated` 空引用。Act1003 的 ComRankTaskMain 用了 `btnHeroName`（[Act1003.lua:70](Assets/StreamingAssets/script/s9/panel/activity/Act1003.lua#L70)），即 Activity 包的 ButtonHeroName。

## 完整调用链（Lua → C#）
```
Activity:showSubPanel(actId=3)                                     [Activity.lua:286]
 tryCreateSubComPanel("comSubParent","ACT_1003",..)                [base.lua:148]
  PANEL_SUB_COM.create                                             [subComPanel.lua:208]
   clsPanel:New → __init__                                         [subComPanel.lua:5]  ← Lua报错帧
    Super().__init__ → fguiNode/base.lua:14 → fetchFguiObj
     clsTemplate.fetchFguiObj                                      [Template.lua:7]
      PACKAGE.loadPackages("Act1003")                              [package.lua:125]
      FGUI_HELPER.createObject("Act1003","ComRankTaskMain",true)   [fguiHelper.lua:17]  ← Lua报错帧
       FairyGUI.UIPackage.CreateObject
        → ConstructFromResource 递归构建组件树                      [GComponent.cs:1402]
         → 子元件 btnHeroName(跨包引用 Activity/ButtonHeroName)
         → child.ConstructFromResource()                           [GComponent.cs:1525]  ← C#栈证据
          → contentItem = packageItem.getBranch()                  [GComponent.cs:1412]
             Activity._branchIndex=en/vi有效 → branches[index]=avxgl3o/q
             → owner.GetItem(itemId) 返回 null
          → return null
          → if(!contentItem.translated)...                         [GComponent.cs:1414]  ← 💥NullRef
```

## branch 分支机制（核心原理）
见 [project_fgui_package](../projects/project_fgui_package.md) 的 branch 章节。要点：
1. **包级 `_branches`**（分支名清单，如 `['en','vi']`）：FGUI 编辑器配，[UIPackage.cs:819-825](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L819-L825) 从 bytes 读。
2. **元件级 `pi.branches`**（元件的 分支→替代资源id 映射）：编辑器配，[UIPackage.cs:936-940](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L936-L940) 读。
3. **运行时 getBranch()**：[PackageItem.cs:61-71](Assets/FairyGUI/Scripts/UI/PackageItem.cs#L61-L71)
   ```csharp
   if (branches != null && owner._branchIndex != -1) {
       string itemId = branches[owner._branchIndex];   // 对应当前分支的替代资源id
       if (itemId != null)
           return owner.GetItem(itemId);               // 包内查不到 → 返回 null ★
   }
   return this;   // 兜底（_branchIndex=-1 时永远走这）
   ```

## 为什么三地表现不同（关键判定）
| 语言 | branchName | Activity 包 _branchIndex | getBranch 结果 |
|------|-----------|------------------------|---------------|
| 大陆(中文) | 无（[language.lua:2](Assets/StreamingAssets/script/base/module/language/language.lua#L2)）| -1 | return this，永远安全 |
| 韩/泰/日 | kr/th/jp | Activity `_branches=['en','vi']` 不含这些 → IndexOf=-1 | return this，**侥幸绕过** |
| 英语/越南 | en/vi | 命中（Activity: en=0,vi=1）| 走分支映射 → 指向不存在的id → null → 💥 |

判定：**只有配了分支的语言才触发分支映射，才暴露断裂**。没配的语言靠 _branchIndex=-1 用默认资源，永远不炸。

## 定位到的断点（解析 bytes 得到）
Activity 包 `ButtonHeroName` (id=g8i7l3i, Component)：
- branch[0]=en → id=avxgl3o **包内不存在**
- branch[1]=vi → id=avxgl3q **包内不存在**

Common 包也有大量 `branch[1]=en → id=None`，但 None 是合法空映射（不炸），无害。

## 关键区分（排查必看）
- `branches[i] == null`（None）→ [PackageItem.cs:65](Assets/FairyGUI/Scripts/UI/PackageItem.cs#L65) `if(itemId!=null)` 跳过，**return this，不炸**
- `branches[i]` 为**非空字符串但包内 GetItem 查不到** → 返回 null → **真崩点**
- 排查脚本若把 None 也当 MISSING 会误报，必须区分。

## 为什么报的是 ComRankTaskMain 不是 ButtonHeroName
- CreateObject 是**原子递归**：一次性构建整棵 ComRankTaskMain 组件树（含所有子元件），任一层失败=整个失败。
- 异常从 ButtonHeroName([GComponent.cs:1414](Assets/FairyGUI/Scripts/UI/GComponent.cs#L1414)) **冒泡**穿过 ComRankTaskMain 构建、CreateObject，回到 Lua 发起帧 createObject(ComRankTaskMain)。
- Lua 只看到发起帧；C# 栈里 `1525 child.ConstructFromResource()` + 重复的 1404/1414 是"递归进子元件时炸"的证据。
- `NullReferenceException` 是裸错误，**不带元件名**；元件名要靠栈递归模式 + bytes 解析反推。
- 对比：顶层组件**找不到**走 [UIPackage.cs:1196](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L1196) 打印 "resource not found" 并返回 null，不进 ConstructFromResource。

## 排查方法论（可复用）
1. 现象"换语言/换地区打开某界面崩溃" → 优先怀疑 FGUI **branch 分支机制 + 资源层**，不是 Lua（Lua 三地一致）。
2. 看 C# 栈：`ConstructFromResource` 递归 + `1414` 空引用 = getBranch 返回 null。
3. 解析崩溃界面所在包 + 其依赖包的 bytes：先看包级 `_branches`（哪些语言配了分支），再看元件级 `branches`（哪个元件映射断）。
4. 对照语言配置 [language.lua](Assets/StreamingAssets/script/base/module/language/language.lua)：中文无 branchName、其它有。
5. 验证：切另一个配了分支的语言（如英语）测试，若也炸→分支映射整体坏；若不炸→单分支漏配。

## 修复方向（编辑器，非代码）
FGUI 编辑器打开 **Activity 包** → 找 `ButtonHeroName` → 修分支映射：
- 补回 en/vi 对应资源（avxgl3o/avxgl3q 对应的元件被删了，映射没同步）；或
- 若各语言按钮一致，删掉分支映射统一用默认。

## 关联文件
| 角色 | 路径 |
|------|------|
| 崩溃入口面板 | [Assets/StreamingAssets/script/s9/panel/activity/Act1003.lua](Assets/StreamingAssets/script/s9/panel/activity/Act1003.lua) |
| 面板创建链 | [base/module/fairyGUI/panel/subComPanel.lua](Assets/StreamingAssets/script/base/module/fairyGUI/panel/subComPanel.lua)、[base/module/node/fguiNode/Template.lua](Assets/StreamingAssets/script/base/module/node/fguiNode/Template.lua) |
| createObject | [base/module/fairyGUI/fguiHelper.lua](Assets/StreamingAssets/script/base/module/fairyGUI/fguiHelper.lua) |
| 包加载/分支设置 | [base/module/fairyGUI/package.lua](Assets/StreamingAssets/script/base/module/fairyGUI/package.lua) |
| 语言配置 | [base/module/language/language.lua](Assets/StreamingAssets/script/base/module/language/language.lua)、[languageConf.lua](Assets/StreamingAssets/script/base/module/language/languageConf.lua) |
| FGUI C# | [UIPackage.cs](Assets/FairyGUI/Scripts/UI/UIPackage.cs)、[PackageItem.cs](Assets/FairyGUI/Scripts/UI/PackageItem.cs)、[GComponent.cs](Assets/FairyGUI/Scripts/UI/GComponent.cs)、[Utils/ByteBuffer.cs](Assets/FairyGUI/Scripts/Utils/ByteBuffer.cs) |

## 后续工作
- [ ] 美术在 FairyGUI 编辑器修复 Activity/ButtonHeroName 分支映射，重新导出 Activity 包
- [ ] 修复后切越南/英语验证 Act1003 不崩；可再跑解析脚本确认 avxgl3o/avxgl3q 映射修复
