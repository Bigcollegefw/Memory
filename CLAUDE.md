# CLAUDE.md

> 放置: `C:\Users\xiang.liu1\.claude\CLAUDE.md` · 所有项目会话自动加载

## 1. 用户上下文

**Lua + FGUI 游戏客户端，新手实习生。追问原理，不要猜。**

- 解释代码给出完整调用链: State → FGUI 组件 → 渲染函数 → 数据源
- 面对提出的需求：分析这个需求，告诉我你打算怎么实现，有不明确的东西需要向我确认。
- 用 Edit 局部替换，不要 Write 整体重写
- 禁止用 Bash sed 改 Lua 代码
- Edit 匹配失败 → `cat -A` 查不可见字符重试；连败 3 次降级：改动少直接告知，改动多 Read+Write
- 代码路径从 `Assets/StreamingAssets/script/` 开始

## 2. 记忆发现

**收到任务先查项目根目录下的 `.claude/MEMORY.md`，按功能模块找，不按赛季。**

> 路径区分: `.claude/memory/` 是项目自定义记忆。**不是** `~/.claude/projects/` 下的 Claude Code 系统记忆目录。所有 Read/Write/Edit 用项目根目录的相对路径。

项目代码从 s1 流向后续赛季（s2→s3→s4→...），大部分模块逻辑跨赛季通用。
搜索时以功能关键词为准：搜"排行榜"而非"s5排行榜"。
如果 MEMORY.md 里写"排行榜 (s4/s5/s6 通用)"，说明这三个赛季的相关经验都在这条记录下。

### 查找流程

1. Read `.claude/MEMORY.md` — 有没有相关功能模块？
2. 有 → Read `.claude/memory/projects/project_xxx.md`（L2 通用经验）
   - 够用 → 开工
   - 需要细节 → 继续 Read `.claude/memory/sessions/session_xxx.md`（L3 具体改动）
3. 没有 → 告诉用户"这个模块还没有历史记忆"，照常开工

### 找到但不完整

告诉用户找到了什么、缺什么。例如:
> "找到了排行榜的 State 映射表和协议模式，但没有联盟排行 tab 的具体记录。先做，做完可 `/summarize-session`。"

## 3. 记忆三层

| 层级 | 文件 | 读时机 |
|------|------|--------|
| L1 | `.claude/MEMORY.md` | 每次任务开始 |
| L2 | `.claude/memory/projects/project_*.md` | 涉及该模块时 |
| L3 | `.claude/memory/sessions/session_*.md` | 需要具体改动细节时 |

## 4. 项目识别

| 特征 | 含义 |
|------|------|
| `s*/panel/` | UI 面板 |
| `s*/module/scene/entity/` | 场景实体 |
| `for_caller.s_*` / `for_maker.c_*` | 客户端-服务端协议 |
| `Assets/StreamingAssets/script/` | Lua 代码根目录 |

## 5. FGUI 层级查询

**用户提到 UI 包/组件时，先查 `.claude/fgui_hierarchy/`，再回答。**

- 入口: Read `.claude/fgui_hierarchy/INDEX.md` → 按包名找到对应 `.md` → 读取组件树
- 每个包文件列出该包所有组件（含面板、弹窗、列表项等），每个组件有子节点缩进树 + ctrl/trans + GList item
- 节点行 - 类型  `name` · 属性`：`data=`customData、`text/title=`文案、`icon/url=`图、`xy/wh=`位置尺寸、`gear=齿轮:控制器[状态]`(Disp显隐/Text文/Icon图/Size大小/Look外观，仅Disp列出可见状态)、`rel→`关联目标；`ctrl:名[状态…]`=控制器及状态
- 子节点为组件/库控件(GButton/GLabel等)实例时：行内也带 `ctrl:名[状态…]`（实例自带的控制器，如 ButtonReservation 实例上的 State），其内部子节点同样缩进递归导出——查"实例里有没有某控制器"直接看节点行尾，不用翻组件定义段
- 命中 → 依据层级关系、子节点名称、组件类型等回答问题
- 未命中 → 告知用户，不要猜组件名和层级结构

---

**这些规则生效的标志**: 新会话自动查 MEMORY.md；修改前先确认位置；不再 Write 整体重写文件。
