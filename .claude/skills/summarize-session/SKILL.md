---
name: summarize-session
description: Summarize the current conversation into structured memory files for future reference. Use when the user types /summarize-session or asks to save session context.
---

# Summarize Session

将当前会话总结为结构化的渐进披露记忆，方便以后做到类似模块时快速定位和参考。

**路径**: 所有记忆文件写入**项目根目录下的 `.claude/memory/`**（如 `d:\y11\client\source\.claude\memory\`）。**不是** `C:\Users\xiang.liu1\.claude\projects\` 下的系统记忆目录。Write/Edit/Read 都用相对于项目根目录的路径。

**原则**: 宁可多记，不要遗漏。以后查的时候上下文缺失，多一条信息可能省一次搜索。

## 1. 确认范围

**回顾对话，锁定功能模块和核心任务。**

- 从对话中推断功能模块名（如 `rank`、`union`、`firebeacon_flag`），让用户确认。**功能名不带赛季前缀。**
- 确认一句话描述（本次核心做了什么）

### 确定适用赛季

**用户没说赛季范围时，AI 主动判断。优先级从高到低：**

**方式1 — 直接问用户**（最快最准）：
> "这次改动是全赛季通用还是只适用某个赛季？"

**方式2 — 当用户也不确定时，AI 自己查**：

1. **看改动文件的路径**: `s5/panel/Rank/Rank.lua` → 至少涉及 s5
2. **搜其他赛季同名文件**: `Glob s*/panel/Rank/Rank.lua`，看 s1~s6 哪些赛季有同名文件
3. **快速对比**: Read 两个赛季的同名文件开头（前 30 行），看结构是否一致
   - 结构一致 → 跨赛季通用
   - 结构不同或仅一个赛季存在 → 单赛季特殊需求
4. **给出推断让用户确认**：
> "搜到 s4/s5/s6 都有 `Rank.lua` 且结构一致，推测全赛季通用。确认吗？还是仅某个赛季？"

最终结论写入 session frontmatter 的 `seasons` 字段，如 `s1~s6 通用` / `仅 s5` / `s4~s6`。

## 2. 提取信息

**从对话中捞取结构化内容，不要遗漏。**

必须提取：
- 改动文件清单（路径 + 操作 + 说明）
- 关键决策及原因（为什么选A不选B，备选方案是什么）
- 可复用模式（代码写法、架构约定、组件使用方式）
- 注意事项/踩坑记录
- 关联模块（已有哪些 project_xxx.md 跟本次相关）

可选提取：
- 关键代码片段（方便以后直接复制参考）
- 后续待办项

## 3. 写 Session 文件

**创建 `.claude/memory/sessions/{project}_{YYYY-MM-DD}_{short-desc}.md`（项目根目录下）。project 用功能名，不带赛季前缀。**

用 YAML frontmatter + 结构化内容：

```markdown
---
project: {project_key}          # 功能名，如 rank/union，不带 s5/s6
date: {YYYY-MM-DD}
seasons: {适用赛季}              # 如 "s1~s6 通用" / "仅 s5" / "s4~s6"
description: {一句话}
related_projects:
  - project_xxx
---

# {功能模块名} ({适用赛季}) - {标题}

## 本次任务
{一句话}

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|

## 关键决策
### {决策标题}
- **选了**: 方案A
- **原因**: ...
- **没选**: 方案B（因为...）

## 可复用模式
{提炼出的通用写法}

## 注意事项
- ...

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | ... |
| 基类 | ... |
| 协议 | ... |

## 后续工作
- [ ] ...
```

命名规范: `.claude/memory/sessions/{project}_{YYYY-MM-DD}_{short-desc}.md`，project 不带赛季前缀，如 `.claude/memory/sessions/rank_2026-06-21_add_filter.md`。

## 4. 更新索引

**Session 写完后，同步更新索引，不能断链。**

- **`.claude/MEMORY.md` (L1)**: 在对应功能模块下插入 session 链接（新项目则新建区块，功能名不带赛季前缀）：
  ```markdown
  ### 项目名 (适用赛季)
  - [.claude/memory/projects/project_xxx.md](.claude/memory/projects/project_xxx.md) — 通用经验
    - [.claude/memory/sessions/session_xxx_2026-06-21_desc.md](.claude/memory/sessions/session_xxx_2026-06-21_desc.md) — 一句话
  ```

- **`.claude/memory/projects/project_xxx.md` (L2)**:
  - **已有 project → 用 Edit 在原有文件上追加，不要新开文件。** 同一个模块只有一个 project 文件。
  - 检查本次是否有跨会话通用的新知识（固定模式、常见坑、架构图），有则 Edit 追加，与已有内容重复则不追加。
  - 在文件末尾添加或更新 `## 相关会话` 小节，链接回新 session。
  - 无 project → 创建 `.claude/memory/projects/project_{name}.md`，提取通用信息（核心文件、技术栈、函数表、组件映射），参考已有 project 文件格式。

## 5. 提交

**完成后列出创建/更新的文件，提醒用户可查看。**

格式举例:
- 新模块: "已创建 `.claude/memory/sessions/rank_2026-06-21_xxx.md` 和 `.claude/memory/projects/project_rank.md`，已更新 `.claude/MEMORY.md` 索引。"
- 已有模块: "已创建 `.claude/memory/sessions/rank_2026-06-21_xxx.md`，已追加通用经验到 `.claude/memory/projects/project_rank.md`，已更新 `.claude/MEMORY.md` 索引。"
