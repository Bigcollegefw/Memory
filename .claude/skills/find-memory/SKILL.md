---
name: find-memory
description: Search the project memory system for relevant historical context. Use when the user types /find-memory <keyword> or asks to look up past work.
---

# Find Memory

搜索项目根目录下的 `.claude/memory/` 记忆库（不是 `~/.claude/projects/` 系统记忆目录），按三层渐进披露返回结果。所有 Read 用相对于项目根目录的路径。L1 命中后只读 L2，用户要细节才深入 L3。

**原则**: 宽搜优于窄搜。搜"排行"能命中"排行榜"，搜"榜单"可能漏掉。读完 L1 就能判断有无。

## 1. 解析输入

**拿到关键词，中英文都试。**

- 用户提供关键词 → 直接使用
- 用户没提供 → 从当前对话上下文推断搜索目标
- 中英文双搜：项目 key 可能是英文（`firebeacon_flag`），功能描述是中文（烽火台）
- **忽略赛季号**: 项目按功能模块组织，非赛季。"s5排行榜"和"s6排行榜"都应匹配"排行榜"。同理搜"联盟"命中所有赛季联盟经验。

## 2. L1 索引搜索

**Read 项目根目录下的 `.claude/MEMORY.md`，按功能模块匹配，不按赛季。**

用关键词匹配：
- 项目名（如 "排行榜"、"Flag"）
- 描述文字
- Session 链接的描述

如果 MEMORY.md 没有匹配 → 直接告诉用户"没有相关记忆"，不继续搜。

## 3. L2 项目记忆搜索

**对每个匹配的项目，Read `.claude/memory/projects/project_*.md`。**

提取：
- 核心文件路径
- 关键技术点
- 已修复的记录

## 4. L3 会话细节搜索（按需）

**只在以下情况深入 session：**

- 用户明确要查具体改动细节
- L2 信息不够回答用户问题
- 关键词命中 session 文件名或描述

否则跳过，节省上下文。

## 5. 汇总输出

**按此格式给出搜索结果：**

```markdown
## 记忆搜索: "{keyword}"

### 匹配的项目
| 项目 | 文件 | 摘要 |
|------|------|------|

### 匹配的会话
| 日期 | 文件 | 摘要 |
|------|------|------|

### 关键发现
- ...

### 建议
- ...

### 没找到？
没有找到与 "{keyword}" 相关的历史记忆。这是一个新领域。
```

## 6. 搜索技巧

**不要过度搜索。不要假装搜了。**

- MEMORY.md 没有匹配 → 直接结束，不要遍历所有 project 文件
- L2 够用 → 不深入 L3
- 找不到就说找不到，不要编造
- 搜索结束匹配有限时，可提及 `/summarize-session` 记录新知识
