---
project: fgui_package
description: FGUI 包的资源目录结构、加载链路、branch 多语言分支机制、FUI bytes 二进制格式与解析方法、换语言崩溃排查
---

# FGUI 包/资源框架 (全赛季通用)

> FGUI 框架层知识，跨 s1~s9 + s1001 通用。本文件是 L2 通用经验，具体案例见相关会话。

## 资源目录结构
`Assets/StreamingAssets/` 下两套运行时资源目录：
- **guiTemplate/**：FGUI 专用源资源（Debug/编辑器模式直接散文件加载）。每个包 = `<包名>/` 子文件夹 + `<包名>_fui.bytes`（描述数据）+ `<包名>_atlas0.png`（图集，所有小图拼一张大图，运行时按 UV 裁切）。
- **assets/res/**：通用 AssetBundle 仓库（真机/发布模式）。按类别分目录：gui_template/（FGUI包打包后）、language/（多语言）、font/、effect/、ui/、scene/ 等。

⚠️ 坑：`guiTemplate/` 顶层还散落着一批旧版 `<包名>_fui.bytes`/`_atlas0.png`（历史遗留），与子文件夹内新版内容不一致。**Debug 加载用子文件夹** `guiTemplate/<包名>/<包名>_fui.bytes`，别看错。

## 资源打包管线（.b 格式，外部工具，全赛季通用）

**`.b` = Unity AssetBundle 的统一后缀**。`assets/res/` 下所有运行时资源都是 `.b`（不只 FGUI）：
- `xxx.png.b` = png 纹理打 bundle（如 HudGui 头顶图标 `assets/res/ui/hud_ui/icon_cao.png.b`）
- `<包名>_atlas0.png.b` = FGUI 图集也打 .b（gui_template 真机模式，如 `act1034_atlas0.png.b`）
- `world_2.b`/`model.b`/`prefab.b` = 场景模型/预制体；`area_xx.b` = 地形块

**打包工具 + 加载器都不在客户端仓库**（与 FGUIProject 同样在外部）：
- `Assets/Editor/` 无 `BuildAssetBundles` 脚本（只有 BuildPlayer 出包/iOS SDK/assetsHelper 路径工具/FGUIHierarchyExporter）。
- `spAssetLoad.clsAssetRequest`（通用 bundle 加载器）源码不在仓库，是 dll 引用。调用：`HRenderer.GetRes(url)`→[HRenderer.cs:212](Assets/csharp/external/HudGui/HRenderer.cs#L212) `spAssetLoad.loadAssetSync(url)`→按 `xxx.png` 找 `xxx.png.b`→取 Texture（映射逻辑在 dll 内）。
- [seasonFileInfo_windows.lua](Assets/StreamingAssets/script/base/module/seasonFileInfo_windows.lua) 第1行「打包工具自动生成，禁止手改」：全量资源清单 `{md5,s,v}`，热更下载校验用。打包工具同时生成它 + 所有 .b。

**新增一张散图**（如部队头顶 HUD 图标）客户端做不了，走美术外部打包流程：源 png 入外部源资源目录 → 打包工具生成 `xxx.png.b` + 更新 seasonFileInfo → 产物同步进 `StreamingAssets/assets/res/`。源目录/工具操作问美术或主程（外部仓库）。

### 两套资源体系别混（重点）
| | FGUI 体系 | HudGui/散图体系 |
|---|---|---|
| 资源位置 | guiTemplate/（Debug 散）/ assets/res/gui_template/*.b（真机） | assets/res/ui/*.b |
| 引用格式 | `ui://包名/资源名`（**只认资源名 name，不认文件夹 path**） | `assets/res/xxx.png`（文件路径） |
| 加载器 | `UIPackage.GetItemByURL`（按 name 查 atlas） | `spAssetLoad.loadAssetSync`（按路径找 .b bundle） |
| 典型用户 | 富文本 `[img]`、GLoader | HudGui HImage、createHudImage |

**互不认账**：FGUI 富文本 `[img]src[/img]` 的 src 交 GLoader（[GLoader.cs:426-429](Assets/FairyGUI/Scripts/UI/GLoader.cs#L426-L429)），只接 `ui://`（LoadFromPackage）或非 ui:// 走 `Resources.Load`（只认 `Assets/Resources/`），**不认 `assets/res/`**；HImage 也不认 `ui://`。→ 富文本里想加图，唯一通路是发进 FGUI 包用 `ui://`；想用 `assets/res/` 散图，只能在 HudGui/HImage 等 spAssetLoad 场景用。

**`ui://` URL 解析**（[UIPackage.cs:672-690 NormalizeURL](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L672-L690)）：第一个 `/` 后**整段**当资源名。`ui://HeroCamp/Image/skill/2026`→name=`"Image/skill/2026"`→查不到。正确：`ui://HeroCamp/<真实资源名>`（编辑器里图的名字，默认=文件名去扩展名，path 字段不参与）。ver2 带分支资源 name=`分支/原名`（如 `en/bg_select`，[UIPackage.cs:930-934](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L930-L934)）。`_itemsByName` 只要有 name 就收（不要求 exported，[UIPackage.cs:952-953](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L952-L953)）。

## 包加载链路
[package.lua:64-73 addPackage](Assets/StreamingAssets/script/base/module/fairyGUI/package.lua#L64-L73)：
- Debug(Win)：`UIPackage.AddPackage("guiTemplate/<包名>/<包名>")`（驼峰，原样包名，散文件）
- 真机：`UIPackage.AddPackageFromBundle(extendResPath("gui_template/<包名>/<包名>"))`（小写下划线，包名小写，bundle）
- [funclib.lua:891 extendResPath](Assets/StreamingAssets/script/base/module/funclib.lua#L891)：`return "assets/res/"..path`
- 包依赖：[package.lua:25-38 getDependPackNames](Assets/StreamingAssets/script/base/module/fairyGUI/package.lua#L25-L38) 读 `_package.dependencies`，跳过 `_language`。

## `_fui.bytes` 里有什么
组件树/控件类型坐标/控制器(Controller)/关系(Relation)/过渡(Transition)/文本/自定义数据(custom data，`----`分隔的 key=value，给 [fguiHelper.lua:192 translateComponent](Assets/StreamingAssets/script/base/module/fairyGUI/fguiHelper.lua#L192) 用)/**分支列表 _branches**/**元件分支映射 branches**。不含图片像素（像素在 atlas png）。

## branch 多语言分支机制（三层）
1. **包级 `_branches`**：分支**名**清单（如 `['en','vi']`）。编辑器→包发布/分支设置里定义。[UIPackage.cs:819-825](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L819-L825) 从 bytes 读。
2. **元件级 `pi.branches`**：每个资源元件的 **分支→替代资源id** 映射（数组，索引对应包级 _branches）。编辑器→对单个资源设分支版本。[UIPackage.cs:936-940](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L936-L940) 读。
3. **运行时切换**：[languageConf.lua:71](Assets/StreamingAssets/script/base/module/language/languageConf.lua#L71) `PACKAGE.setBranch(branchName)` → [package.lua:167](Assets/StreamingAssets/script/base/module/fairyGUI/package.lua#L167) `UIPackage.branch = branchName` → [UIPackage.cs:130-144](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L130-L144) 遍历所有包设 `_branchIndex = Array.IndexOf(_branches, value)`。
4. **取资源** [PackageItem.cs:61-71 getBranch()](Assets/FairyGUI/Scripts/UI/PackageItem.cs#L61-L71)：
   - `branches != null && owner._branchIndex != -1` 时，`itemId = branches[_branchIndex]`；`itemId != null` 则 `return owner.GetItem(itemId)`（查不到返回 **null**）；`itemId == null` 落 return this。
   - `_branchIndex == -1`（包无分支或当前语言不在分支表）→ return this（用默认资源，安全）。
5. **构建** [GComponent.cs:1412-1414](Assets/FairyGUI/Scripts/UI/GComponent.cs#L1412-L1414)：`contentItem = packageItem.getBranch()`；若 null，`contentItem.translated` → **NullReferenceException**。

### 语言→分支名配置 [language.lua:1-44](Assets/StreamingAssets/script/base/module/language/language.lua#L1-L44)
| 语言 | branchName | resFolder |
|------|-----------|-----------|
| 中文(大陆) | **无** | cn |
| 繁中 | zh | zh |
| 韩国 | kr | kr |
| 日本 | jp | zh |
| 英语 | en | en |
| 越南 | vi | vi |
| 泰国 | th | th |

**中文无 branchName → branch=nil → 所有包 _branchIndex=-1 → getBranch 永远 return this**。这是大陆必不崩的根本原因。

### 多语言两套机制（别混）
- **FGUI branch**：元件级换资源，存 `_fui.bytes`，getBranch 触发（本文件主题）。
- **assets/res/language/<resFolder>/**：路径级换资源，[LANGUAGE.convResPath](Assets/StreamingAssets/script/base/module/language/language.lua#L158) 把路径转 `language/<resFolder>/...`，translateComponent 替换 `src`/`icon` 时用。

## FUI bytes 二进制格式（解析用，可复用）
**大端 big-endian**（magic `46 47 55 49`="FGUI"，version `00 00 00 06`=6）。
- header：`magic(uint)` + `version(int, ver2=version>=2)` + `compressed(bool,1B)` + `id(ReadString)` + `name(ReadString)` + `Skip(20)` → `indexTablePos`
- indexTable(@indexTablePos)：`segCount(1B)` + `useShort(1B)` + segCount个指针(2或4B, 相对indexTablePos) → 各block位置
- blocks：0=dependencies+pkg_branches；1=items；2=sprites；4=stringTable；5=stringTable补充
- 读取原语：`ReadS()`=ushort index→stringTable(65534=null,65533=空串)；`ReadString()`=ushort len+utf8；`ReadBuffer()`=int len+skip；`ReadShort/Int`=BE 有符号
- item(块1) 格式：`nextPos(int)` + `type(byte)` + id/name/path/file(`ReadS`×4) + `exported(bool)` + width/height(int×2) + switch(按type) + ver2段
- ver2段：`branch(ReadS, 归属分支名)` + `branchCnt(byte)` + 若>0且branchIncluded:`branches=ReadSArray(branchCnt)` + `highResCnt(byte)`+...
- PackageItemType 枚举 [FieldTypes.cs](Assets/FairyGUI/Scripts/UI/FieldTypes.cs)：Image=0,MovieClip=1,Sound=2,Component=3,Atlas=4,Font=5,Swf=6,Misc=7,Unknown=8,Spine=9,DragoneBones=10
- switch 各 type 读取：Image(scaleOption byte;==1读5个int;+smoothing bool)；MovieClip(bool+ReadBuffer)；Component(extension byte+ReadBuffer)；Font(ReadBuffer)；Spine/DragonBones(2 float)；Atlas/Sound/Misc(无)
- Python 解析：用 `struct.unpack_from('>'+fmt,...)`（BE），封装 rs/rstr/rS/readbuf，可批量读出 依赖包/分支/元件branches映射/定位断裂。环境 Python：`/c/Users/xiang.liu1/AppData/Local/Programs/Python/Python314/python`。⚠️ Windows 控制台 GBK 编码——输出用 ASCII，别用 emoji/中文（否则 UnicodeEncodeError）。

## 换语言/地区崩溃 排查方法论
1. Lua 三地一致 → 怀疑 FGUI **branch 分支 + 资源层**。
2. 看 C# 栈：`ConstructFromResource` 递归 + `1414` 空引用 = getBranch→null。
3. 解析崩溃界面所在包 + 依赖包 bytes：包级 `_branches`（哪些语言配分支）→ 元件级 `branches`（哪个元件断）。
4. **区分**：`branches[i]=null` 合法不炸（return this）；`branches[i]`非空但包内不存在才是真崩点（GetItem→null）。
5. 栈里 `1525 child.ConstructFromResource()` + 重复 1404/1414 = "子元件构建时炸"，不是顶层组件找不到（顶层找不到走 [UIPackage.cs:1196](Assets/FairyGUI/Scripts/UI/UIPackage.cs#L1196) 打印 "resource not found" 并返回 null，不进 ConstructFromResource）。
6. 验证：切另一个配分支的语言测试。

## FGUIHierarchyExporter 工具（导出层级+属性到 .claude/fgui_hierarchy/）
Unity Editor 菜单 **FGUI > Export All Package Hierarchies**，遍历 guiTemplate 所有包，对每个 Component 调 `CreateObject` 实例化后导出层级+控件属性到 md。393 包一次跑完。
- **架构关键**：用 CreateObject 站在 FGUI 已解析的对象模型上读属性，**不从 bytes 硬解析组件内部**（rawData 要复刻 ConstructFromResource 极复杂）。bytes 解析只适合包级/元件级外壳（见换语言崩溃排查）。
- **导出字段**（节点行 `- 类型 \`name\` · 属性`）：`data=`customData、`text/title=`文案、`icon/url=`图、`xy/wh=`位置尺寸、`gear=齿轮:控制器[状态]`、`rel→目标[类型+类型…]`关联（`PARENT`=父组件目标；锚边类只平移跟随，**Ext 边延伸类目标位移时反向改自身宽高、收缩过零=控件消失**，Width/Height/Size 尺寸同步，`%`按比例）；组件头 `size:`=设计尺寸（运行时全屏面板被 makeFullScreen 拉成 GRoot 尺寸，比例适配排查的换算基准）；组件顶部 `ctrl:名[状态…]`=控制器及状态。
- **齿轮 gear=**：反射读 `GObject._gears` 遍历 10 种齿轮（0=Disp 1=XY 2=Size 3=Look 4=Color 5=Anim 6=Text 7=Icon 8=Disp2 9=FontSz），列控件被哪些 controller 经什么齿轮控制；仅 GearDisplay(Disp) 列可见状态。⚠️ `GetGear(i)` 懒创建，判断配置用 `g.controller!=null` 或反射读 _gears。
- **atlas 加载**：[EditorLoadResource](Assets/Editor/FGUIHierarchyExporter.cs#L147) 始终返回 null（导出只要结构、不渲染，解码 atlas 无意义）。FGUI 警告（texture not found / should be a component）无害，看 Done 日志为准。
- **写业务页面**：导出给结构骨架（够写 getWidgetChild/setControllerIndex/addItemFromPool）；业务逻辑（控件 API/封装函数/协议/交互）参考同类现成页面。
- **relations**：反射读 `Relations._items`（目标）+ `RelationItem._defs`（类型/percent）。RelationItem/RelationDef 是 internal（无 asmdef，Editor 程序集引用不到类型），只能反射不能 typeof。目标为父组件时（bytes targetIndex=-1）实例 name 是空串，须判 `t==obj.parent` 输出 `PARENT`（UnionBox n116 4:3 消失案：btnWenhao 的 PARENT[Bottom_Bottom] 曾因此隐身，n116→n117 的 TopExt_Top 在面板 720→960 拉高链式下移时把高度压成负数；UI 同学 2026-09-21 删该关联修复）。

## 跨包粘贴"悬空引用"排查（2026-11-27 GVGLeagueTeam/SetTroopsNew 案例，全赛季通用）

**表现**：编辑器里组件显示红框 ×；层级导出里该节点 `wh=0x0` 无子节点无控制器（坐标仍是设计值，如三张卡间距 206 按 190 宽排的）；运行时不报错但节点是**空 GComponent**（[GComponent.cs:1519-1528](Assets/FairyGUI/Scripts/UI/GComponent.cs#L1519-L1528) `pkg.GetItem(src)` 为 null → `NewObject(type)`）。

**包/资源/实例/引用**：包=资源文件夹（各有 8 位 id，如 Act1013=`464mdfxo`、GVGLeagueTeam=`gvgl2026`、Common=`8j9fnm87`、Common_img=`hz0pqm7n`）；资源=包里一个元件（id+名字）；组件里的"实例"记着 `src`=目标资源 id + `pkgId`=目标所在包 id（**同包省略 pkgId**，跨包才写，`ui://包id资源id`）。跨包引用有两种做法：真跨包引用（包 dependencies 里登记，package.lua getDependPackNames 自动加载）或把资源复制进本包（项目惯例）。

**三步排查**（**客户端 bytes ≠ 编辑器工程，两边要分别核对**）：
1. **客户端 bytes**：解析包 dependencies + 每个组件子节点的 `src/pkgId` 是否在元件表（见下方"组件内解析"）。悬空 = src 不在表里、也不是跨包。
2. **编辑器工程**：`D:\y11\designer\branch\<分支>\FGUIProject\assets\<包名>\package.xml` 登记的 `id` ↔ 磁盘文件（`path`+`name`）。"登记了但文件不在" = 编辑器画 ×。
3. **SVN**（工作副本根 `D:\y11\designer`）：`svn status` 干净 + `svn ls <路径>` 查不到 = 从未提交；`svn log -v` 看哪次提交漏了。典型成因：策划本机新文件覆盖了旧路径但只提交了 `D`，新文件停在未版本控制状态——他本机正常，别人更新下来全是 ×。

**发布产物滞后**：客户端 `guiTemplate/<包>/<包>_fui.bytes` 是某次发布的快照，可能既含已删元件、又缺新元件（中间态发布）。判断"包里有没有某组件"以 bytes 为准，别只看 mtime 或层级导出。

**组件 rawData 内解析（在上文 bytes 格式基础上，stringTable 共用）**：
- 块 0：`sourceWidth(int) sourceHeight(int)`…；块 1 控制器：每条 `nextPos(short 相对)` + 子索引表，子块 0=`name(ReadS) autoRadioGroup(bool)`，子块 1=`pageCount(short)` + **pageId/pageName 逐对交错** `ReadS`×2，随后（version≥2）`homePageType(byte)`（1=跟常量再读 short；0/2/3 其他），子块 2=actions
- 块 2 子节点：每条 `dataLen(short)` + 子索引表，子块 0=`type(byte, ObjectType 枚举) + src(ReadS) + pkgId(ReadS)`，子块 1=`tooltips(ReadS) + groupId(short)`，子块 2=齿轮列表：每条 `gearIndex(byte) + controllerIndex(short)` + 各齿轮数据；**GearDisplay/GearDisplay2 = `cnt(short)` + pages(ReadSArray)**，pages 里是**编辑器页 id 不是运行时下标**
- 块 3=relations。实例自带 `visible="false"` 序列化在对象头（Setup_BeforeAdd 尾部 `if (!ReadBool()) visible=false`），与齿轮无关

**齿轮显示 ≠ 对象可见（两层独立开关）**：GearDisplay.Apply → `CheckGearDisplay` → `_internalVisible` → `ChildStateChanged` 只管把 displayObject **加进/移出渲染列表**；对象自身的 `GObject.visible`（XML `visible="false"` 读进 `_visible`）→ `internalVisible2 = _visible && group` → `displayObject.visible`。**XML 默认隐藏的节点，齿轮页设对了也不显示，必须 Lua 显式 `setVisible(true)`**（主编队/乌巢/GVG 的 ButtonSoldier `n16` 都是 `setVisible(true)` + `Hide=1` 双管齐下）。排查"齿轮不生效"先看 XML 该节点有没有 `visible="false"`。

## GList 布局与溢出机制 (2026-09-07, 全赛季通用)
源码 [GList.cs](Assets/FairyGUI/Scripts/UI/GList.cs) UpdateBounds（非虚拟分支）。**"子项显示不出来"= 布局把子项排/换到视口外 + 溢出处理决定能否看见，缺一不可**：
- 布局：**单行横排**=x 累积永不换行；**横排流动**(列数=0)=按视口宽度换行（`curX+child.width>viewWidth`）；横排流动+列数>0+自动调整子项=按个数换行+按比例压缩填满（**拉宽视口无效**，只改压缩比例）
- 溢出处理：可见=画出界（可能被后画的兄弟盖住）/ 隐藏=裁 / 滚动=视口 mask 裁剪+可拖（**能否滑动是逐列表配置，非 GList 默认能力**）
- **方向错配坑**：流式换行造成垂直溢出 + 只配水平滚动 → 子项掉第二行且永远滚不到 → 彻底消失。溢出方向必须与滚动方向一致
- 诊断法：临时 `list:setWidth(加大)` 看子项是否冒出（流式布局子项位置依赖视口宽度），验证后删
- 案例：act1105 任务面板 rewardList（见 [act1105_fishing_2026-09-07](../sessions/act1105_fishing_2026-09-07_fake_bait_glist_layout.md)）

## 关键文件
| 角色 | 路径 |
|------|------|
| 包加载/分支设置 | [base/module/fairyGUI/package.lua](Assets/StreamingAssets/script/base/module/fairyGUI/package.lua) |
| createObject/translateComponent | [base/module/fairyGUI/fguiHelper.lua](Assets/StreamingAssets/script/base/module/fairyGUI/fguiHelper.lua) |
| 面板创建链 | [base/module/fairyGUI/panel/subComPanel.lua](Assets/StreamingAssets/script/base/module/fairyGUI/panel/subComPanel.lua)、[base/module/node/fguiNode/Template.lua](Assets/StreamingAssets/script/base/module/node/fguiNode/Template.lua) |
| 语言配置 | [base/module/language/language.lua](Assets/StreamingAssets/script/base/module/language/language.lua)、[languageConf.lua](Assets/StreamingAssets/script/base/module/language/languageConf.lua) |
| 资源路径 | [base/module/funclib.lua](Assets/StreamingAssets/script/base/module/funclib.lua) (extendResPath) |
| FGUI C# | [UIPackage.cs](Assets/FairyGUI/Scripts/UI/UIPackage.cs)、[PackageItem.cs](Assets/FairyGUI/Scripts/UI/PackageItem.cs)、[GComponent.cs](Assets/FairyGUI/Scripts/UI/GComponent.cs)、[Utils/ByteBuffer.cs](Assets/FairyGUI/Scripts/Utils/ByteBuffer.cs)、[UI/FieldTypes.cs](Assets/FairyGUI/Scripts/UI/FieldTypes.cs) |
| 资源目录 | [Assets/StreamingAssets/guiTemplate/](Assets/StreamingAssets/guiTemplate/)、[Assets/StreamingAssets/assets/res/](Assets/StreamingAssets/assets/res/) |

## 相关会话
- [fgui_package_2026-07-31_branch_i18n_crash.md](../sessions/fgui_package_2026-07-31_branch_i18n_crash.md) — 换越南/英语打开 Act1003 崩溃：根因 Activity 包 ButtonHeroName 分支映射断裂 + 完整 bytes 解析定位法
- [fgui_package_2026-08-12_hierarchy_exporter_props.md](../sessions/fgui_package_2026-08-12_hierarchy_exporter_props.md) — 增强 FGUIHierarchyExporter：导出控件属性+齿轮全貌(gear=)+atlas 加载回退+CLAUDE.md 节点行读法
- [gvg_2026-12-15_formation_settroopsnew.md](../sessions/gvg_2026-12-15_formation_settroopsnew.md) — 跨包粘贴悬空引用三步排查（客户端 bytes / 策划工程 package.xml / SVN）、组件 rawData 内的控制器与齿轮解析、GearDisplay 与对象 visible 两层开关（n16 案例）
