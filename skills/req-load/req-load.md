---
name: req-load
description: "从 .claude/requirements/ 重建需求文档理解：开发/讨论/估算某功能前，加载对应需求分析（归类表、流程、待确认、图的判断），校验源文档哈希是否过期（过期→转 req-analyze 增量更新），需要像素级细节时按文件内重建命令下钻 dump。用户要开发某需求功能、提到需求文档名、或新会话要恢复需求上下文时使用。"
---

# 从 requirements/ 重建需求理解

新会话没有上次分析的记忆；`.claude/requirements/<文档名>.md` 就是那份记忆，本 skill 把它装回来，不重新打开 xlsx。

## 步骤

1. **发现**：Glob `.claude/requirements/*.md`，按文件名、frontmatter status、正文关键词匹配用户说的功能。
   - 没命中 → 告知该功能没有历史需求分析；用户能给 xlsx 路径就转 req-analyze 首析。
2. **加载**：Read 分析文件全文（单文件设计为一次读完，约 2~4k token）。
3. **新鲜度校验**（source 路径可达时）：

   ```bash
   python -c "import hashlib;print(hashlib.sha256(open(r'<source路径>','rb').read()).hexdigest())"
   ```

   与 frontmatter.sha256 一致 → 直接用。不一致 → 告知文档已变，建议增量更新，经用户确认转 req-analyze；**不要静默用旧分析**。源文件已移走/删除 → 说明无法校验，按现状使用并提示。
4. **下钻**（做具体界面/落地某数值才需要，泛读阶段不做）：
   - 按分析文件「重建提取」节重跑脚本恢复 dump 和图片
   - 只读目标 sheet 的 txt/tsv + 目标图（含 tile）；图的旧转录在「图的判断」节，先用它，缺什么补看什么，不重看全量图
5. **边界**：requirements 只回答「策划要什么」。实现模式/调用链/踩坑在 memory/（先查 MEMORY.md）；待确认清单里 ☑ 的才是定稿口径，☐ 的要带进开发讨论。
