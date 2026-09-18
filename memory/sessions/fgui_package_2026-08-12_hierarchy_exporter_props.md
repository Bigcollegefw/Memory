---
project: fgui_package
date: 2026-08-12
seasons: 全赛季通用（框架层，s1~s9 + s1001）
description: 增强 FGUIHierarchyExporter——从只导层级升级到导出控件属性 + 控制器齿轮全貌；含 atlas 加载回退、CLAUDE.md 节点行读法
related_projects:
  - project_fgui_package
---

# FGUIHierarchyExporter 工具增强 (全赛季通用) - 导出控件属性 + 齿轮全貌

## 本次任务
原 [FGUIHierarchyExporter.cs](Assets/Editor/FGUIHierarchyExporter.cs) 只导组件层级树（类型+名字），导不出控件属性。增强它，让 `.claude/fgui_hierarchy/` 能支撑"照着 FGUI 写业务 Lua 代码"。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 增强 | [Assets/Editor/FGUIHierarchyExporter.cs](Assets/Editor/FGUIHierarchyExporter.cs) | AppendChildLine 节点行后加属性；新增 DescribeProps/DescribeGears/DescribeRelations + Truncate/ShortRes/PageIdToName |
| 回退 | 同上 [EditorLoadResource](Assets/Editor/FGUIHierarchyExporter.cs#L147) | 始终返回 null（不解码 atlas） |
| 文档 | [.claude/CLAUDE.md](.claude/CLAUDE.md) | 第5节加节点行读法（一行字段说明） |

## 关键决策

### 站在 FGUI 对象模型上读属性，不从 bytes 硬解析
- **选了**: 继续用 `pkg.CreateObject(name)` 实例化 GComponent 对象树，直接读 GObject 公开属性
- **原因**: 组件内部属性在 Component 的 rawData(ReadBuffer)，自己解析要复刻 ConstructFromResource+Setup_BeforeAdd+Setup_AfterAdd 全套（几百行）；CreateObject 让 FGUI 替你解析好，读属性是一行代码
- **没选**: 从 _fui.bytes 硬解析组件内部。bytes 解析只适合包级/元件级外壳信息（见 [[fgui_package_2026-07-31_branch_i18n_crash]] 的依赖/分支定位）

### 齿轮导出：遍历所有齿轮，不只 GearDisplay
- **选了**: DescribeGears 反射读 `GObject._gears`，遍历 10 种齿轮，列控件被哪些 controller 经什么齿轮控制；仅 GearDisplay(Disp) 列可见状态，其它只标 controller 关联
- **原因**: controller 是通用多状态机（页面/按钮状态/品质/业务态），GearDisplay 只反映"可见性"，只导它会片面（漏掉 Text/Icon 换文换图）
- **没选**: 只导 GearDisplay（pg=，片面）；深究每个齿轮各页取值（结构复杂、价值低）

### atlas 加载：EditorLoadResource 返回 null（不解码）
- **选了**: 始终返回 null，接受 FGUI 的 "texture not found" 等警告
- **原因**: 导出只读结构（全来自 _fui.bytes），不渲染、不要纹理；解码 atlas 对导出零贡献
- **没选**: 返回 byte[] 让 FGUI 解码（试过，消警告但白解码 393 张图，还引出 "should be a component" 等更多警告，已回退）

## 可复用模式

### 控件属性 API（CreateObject 实例化后直接读）
- 通用：`obj.data`(customData)、`obj.x/y/width/height`、`obj.relations`
- 文本：`obj.asTextField.text`；标题：`obj.asButton/asLabel/asComboBox.title`
- 图：`obj.asImage.url` / `obj.asLoader.url` / `obj.asButton.icon`
- GObject 基类 `text`/`icon` 是 virtual（多态），用 asXxx 精确分类更清晰

### 齿轮（controller 关联）
- 索引→类型：0=Disp 1=XY 2=Size 3=Look 4=Color 5=Anim 6=Text 7=Icon 8=Disp2 9=FontSz（[GObject.cs GetGear switch](Assets/FairyGUI/Scripts/UI/GObject.cs#L1271)）
- `GetGear(i)` **懒创建**（null 时 new），不能用它判断"有没有配齿轮"
- 判断配置：`g.controller != null`（懒创建空壳 controller 为 null）
- 避免懒创建副作用：反射读 `typeof(GObject).GetField("_gears", NonPublic|Instance)`
- GearDisplay.pages 是 pageId 数组，用 Controller.GetPageId/GetPageName 映射成名

### 反射读 private（Editor 工具可行）
- `Relations._items` 是 private（FGUI 没公开读取 API），反射取 RelationItem.target
- Editor 环境反射安全；运行时热更代码不建议

## 注意事项
- `obj.data` = customData（[translateObject](Assets/StreamingAssets/script/base/module/fairyGUI/fguiHelper.lua#L77) 用 object.data 读，导出实测有值如 `data=text=14773----...`）
- 导出时 FGUI 警告（texture not found / should be a component）都是 CreateObject 实例化的副作用，**不影响导出结果**（结构来自 bytes）；以 Console 顶部 `[FGUI Export] Done: N success, 0 failed` 为准
- 顶层散文件坑：guiTemplate/ 顶层有旧版散文件，Debug 加载用子文件夹（见 project 通用经验）
- Windows 控制台 GBK：Python 解析脚本输出别用 emoji/中文

## 导出信息够不够写业务页面
- **结构层面够**：控件名/类型/层级/controller(名+状态+归属)/list item/customData/text/icon/xy —— 写 getWidgetChild/setControllerIndex/addItemFromPool 全够
- **业务逻辑导出给不了**：FGUI 控件 API（GList 怎么操作）、项目封装函数、协议/数据源、交互流程 —— 靠参考同类现成页面
- 方法论：查导出 md 拿骨架 + 抄功能相近的现成页面业务模式（如写拜师页参考 [HeroSample.lua](Assets/StreamingAssets/script/s1/panel/heroSample/HeroSample.lua)）

## 关联文件
| 角色 | 路径 |
|------|------|
| 工具本体 | [Assets/Editor/FGUIHierarchyExporter.cs](Assets/Editor/FGUIHierarchyExporter.cs) |
| 导出产物 | [.claude/fgui_hierarchy/](.claude/fgui_hierarchy/)（每包一个 md + INDEX.md） |
| 读法文档 | [.claude/CLAUDE.md](.claude/CLAUDE.md) 第5节 |
| FGUI 对象模型 | [GObject.cs](Assets/FairyGUI/Scripts/UI/GObject.cs)、[GComponent.cs](Assets/FairyGUI/Scripts/UI/GComponent.cs)、[Gears/GearBase.cs](Assets/FairyGUI/Scripts/UI/Gears/GearBase.cs)、[Gears/GearDisplay.cs](Assets/FairyGUI/Scripts/UI/Gears/GearDisplay.cs) |
