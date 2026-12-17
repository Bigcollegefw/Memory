# FGUI 层级导出字段速查

> 配套 `.claude/fgui_hierarchy/*.md`（由 [Assets/Editor/FGUIHierarchyExporter.cs](../Assets/Editor/FGUIHierarchyExporter.cs) 生成，Unity 菜单 FGUI > Export All Package Hierarchies）。
> 本文件在导出目录**外**——导出器每次运行会整目录删除重建，速查不能放里面。UI 导出新包后记得重跑导出器。

## 组件段头

```
## 组件名  `id`
size: 设计宽x高
ctrl: `控制器名`[状态1,状态2,…] （组件根控制器及状态页）
trans: `过渡名` …
```

- `size:` = **设计尺寸**（编辑器画布）。运行时全屏面板会被 makeFullScreen 拉成 GRoot 尺寸（4:3 下 720→960），关联/位移全以设计尺寸为基准换算——不看它就对不上数值。

## 节点行格式

`- 类型 \`name\` · id=… · data=… · text/title=… · icon=… · xy/wh=… · grp=… · gear=… · rel→… · ctrl:…`

| 字段 | 含义 |
|------|------|
| `id=n18_j0fz` | 子节点 id，仅 id≠名字时导出。**Unity 场景 GameObject 名 = 此 id**。跨包复制组件保留子节点 id：前缀=节点"出生地"组件（与宿主组件 id 无关，一组件内可多前缀混居）；grep id 一次命中原始模板+所有拷贝（运行时节点名→md 反查入口）。注意：id 前缀只保证找到出生地，确认"真正在用的"要交叉比对节点名/坐标/控制器 |
| `data=` | customData，编辑器填的自定义数据。`----`分隔 key=value（fguiHelper translateComponent 靠它做 src=/text=/icon= 翻译） |
| `text/title=` | 文案（TextField=text，按钮/标签=title） |
| `icon/url=` | 图资源 |
| `xy/wh=` | 位置尺寸（设计坐标系） |
| `grp=` | 组归属。普通组的成员运行时仍是父容器的 child，缩进树看不出归属，故显式标注 |
| `→ item:` | GList 的 item 模板 url |

## gear=（齿轮：控制器经何种齿轮控制该控件）

格式 `gear=齿轮:控制器[状态…]`，列出该控件所有已配置齿轮：**Disp**显隐 / XY 位置 / Size 大小 / Look 外观 / Color 颜色 / Anim 动画 / **Text 文案**（按控制器状态换文本，常配语言 id）/ Icon 图 / FontSz 字号（Disp 和下面说的 Disp2 这两类列出可见状态）。

- `Disp` 和 `Disp2` 都列出可见状态。同一个控件两者都有时：`Disp2:c[页…]` 表示与 Disp 取**且**，`Disp2:c||[页…]` 表示取**或**，`[*]` 表示全部页。例：`Disp:state[报名队长达标],Disp2:identity[队长]` 只有两边都在列出的页上才显示。

## rel→（关系：目标[类型+类型…]）

- `PARENT` = 父组件
- 锚边类 `Center_Center`/`Bottom_Bottom` 等：只平移跟随目标
- **Ext 边延伸类 `TopExt_*`/`LeftExt_*` 等：目标位移时反向改自身宽高，收缩过零=控件消失**（布局消失类 bug 重点怀疑对象）
- `Width`/`Height`/`Size`：尺寸同步
- `%` 后缀：按比例换算

## TextField 排版属性（多语言溢出/收缩问题必看）

| 字段 | 含义 |
|------|------|
| `fsz=字号` | 恒导出 |
| `align=` | 仅非左对齐导出（Center/Right） |
| `autoSize=` | 仅非 None 导出：**None**=框不变文字可溢出（默认，不导出）/ **Both**=框随内容变宽高（长文案撑框元凶）/ **Height**=高度随内容 / **Shrink**=框不变缩小字号塞入 / **Ellipsis**=框不变超出截断加省略号 |
| `singleLine` | 仅 true 导出 |

## 实例自带的 ctrl

子节点为组件/库控件（GButton/GLabel 等）实例时，行内也带 `ctrl:名[状态…]`（实例自带的控制器，如 ButtonReservation 实例上的 State），其内部子节点同样缩进递归导出——查"实例里有没有某控制器"直接看节点行尾，不用翻组件定义段。

## 检索路径

- 按包名：INDEX.md → 包 md → 组件段
- 按运行时 GameObject 名（如 `n18_j0fz`）：全库 grep 该 id → 所有宿主组件（原始+拷贝）
- 按 id 前缀找出生地组件：grep 前缀命中组件段头 `## 名 \`前缀…\``
