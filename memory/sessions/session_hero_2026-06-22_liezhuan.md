---
project: hero
date: 2026-06-22
seasons: s1~s9 + s1001 通用
description: 英雄营地新增列传按钮，从 HeroBase.LieZhuan 读文本，用 n1593 面板 + listText 展示
related_projects:
  - project_hero
---

# 英雄列传 (s1~s9 + s1001 通用) - 列传按钮与文本展示

## 本次任务
在 HeroCamp 的 `groupShowControl` 区域新增 `btnLiezhuan` 按钮，点击后弹出列传面板 (`n1593`)，读取 `HeroBase.lua` 中的 `LieZhuan` 字段并通过 `listText` 展示。切换英雄时自动刷新列传内容。

## 改动文件

| 操作 | 文件路径 | 说明 |
|:--|:--|:--|
| 修改 | `s7/panel/hero/logic/heroCamp/my.lua` | 新增 `btnLiezhuan` 按钮绑定、`updateLiezhuanContent()` 方法、`updatePanel()` 中调用刷新 |

## 关键决策

### 1. close 按钮不在 getBtnConf() 中绑定

- **选了**: 在 `btnLiezhuan` 的 `onTouchUp` 中动态绑定，用 flag `_bLiezhuanCloseInit` 保证只绑一次
- **原因**: `getBtnConf()` 在 `logicBase.__init__` 时执行，此时 `n1593` 子组件内部节点 (`close`) 尚未加载完成，`getWidgetChild("close")` 返回 nil → 报 `close:not found`
- **没选**: 放 `init()` 中直接绑（同样太早，`n1593` 可能未就绪）

### 2. LieZhuan 数据读 DATA_HERO_BASE 而非 DATA_CENTER

- **选了**: `DATA_HERO_BASE.getHeroInfoByType(heroType).LieZhuan`
- **原因**: `LieZhuan` 是静态配置（语言文本 ID），所有英雄都有，存在 `autocode/HeroBase.lua`。`DATA_CENTER.getHeroInfo()` 只对已拥有的英雄有数据
- **没选**: `DATA_CENTER.getHeroInfo()`（未拥有英雄返回 nil，拿不到 LieZhuan）

### 3. updateLiezhuanContent() 放在 updatePanel() 中调用

- **选了**: 在 `updatePanel()` 末尾加 `self:updateLiezhuanContent()`，内部 guard 检查 controller 是否为 1
- **原因**: 切换英雄时列传面板若处于打开状态，需自动刷新为新英雄的描述
- **踩坑**: `btnLiezhuan` 中必须先 `setControllerIndex("Liezhuan", 1)` 再调 `updateLiezhuanContent()`，否则 guard 直接 return（此时 controller 还是 0）

### 4. listText 填充方式参考 Rules.lua

- **选了**: `FGUI_HELPER.createObject("Common", "Com_RichText")` → `setTextById(liezhuanId)` → `listText:addItem(item)`
- **原因**: 项目内标准写法，每次打开重新创建（不是复用），无需 `setWidth` / `scrollPosY`
- **参考**: `s2/panel/rules/Rules.lua`

## 可复用模式

### 子组件按钮延时绑定 (flag 模式)

```lua
-- 用于按钮所在子组件初始化时才加载的场景
if not self._bXxxInit then
    self._bXxxInit = true
    panel:getWidgetChild("subCom"):getWidgetChild("btn"):setTouchUpFunc(function()
        ...
    end)
end
```

### 读表区分：静态 vs 动态

| | DATA_HERO_BASE | DATA_CENTER |
|:--|:--|:--|
| 是什么 | 静态配置表 | 运行时动态数据 |
| 来源 | `autocode/HeroBase.lua` | 服务器协议下发 |
| 谁有数据 | 所有英雄 | 仅已拥有英雄 |
| 访问方式 | `getHeroInfoByType(heroType)` | `getHeroInfo(heroType)` |

### FairyGUI 面板显隐用 Controller

```lua
panel:setControllerIndex("Liezhuan", 1)  -- 显示
panel:setControllerIndex("Liezhuan", 0)  -- 隐藏
```
Controller 状态绑定在 GComponent 实例上，每次进入页面重新创建，不会残留。

### Panel 上调用定时器用 self 而非子组件

```lua
-- ✅ self (logicObj) 有 createOnceTimer (来自 PANEL_LOGIC_BASE)
self:createOnceTimer(function() ... end, 0)

-- ❌ GComponent 没有这个方法
comLiezhuan:createOnceTimer(...)  -- nil error
```

## 注意事项

- `getWidgetChild` 是递归搜索的，不关心中间层级
- 但子组件内部节点加载有延迟，`__init__` 阶段可能找不到
- 协议 `s_` 前缀是客户端发，`c_` 前缀是服务端发（与直觉相反）
- `n1593` 下的 `listText` 是 GList，需要用 `Com_RichText` 作为子项来渲染富文本
- `setTextById(id)` 传语言 ID，内部根据当前语言查表

## 关联文件

| 角色 | 路径 |
|:--|:--|
| 直接修改 | `s7/panel/hero/logic/heroCamp/my.lua` |
| 参考写法 | `s2/panel/rules/Rules.lua` |
| 静态数据源 | `autocode/HeroBase.lua` |
| 语言文本 | `autocode/Language/CN/10.lua` |
| Logic 基类 | `base/module/fairyGUI/panel/logicBase.lua` |
| Panel 基类 | `base/module/fairyGUI/panel/base.lua` |
