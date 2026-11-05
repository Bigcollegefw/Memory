---
name: commit-github
description: 把本地改动提交并推送到 GitHub 远程仓库。按需先从源目录同步、扫描密钥防泄露、自动生成 commit message、推送并校验 hash 一致。用户说"提交/push/同步到 github"或输入 /commit-github 时使用。
---

# Commit GitHub

把本地 git 仓库的改动提交并推送到它的 GitHub remote。通用流程**路径无关**：指哪个仓库就推哪个，运行时用 cwd 或用户给的路径；已配置过的仓库直接走 §0 档案，零提问直推。

**铁律**：绝不把密钥/凭据推上去，提交前必须扫一遍。

## 0. 已知仓库档案

**Memory 备份仓库**（说"提交/同步到 github"默认指它）：

- 本地路径: `d:\y11\client\source\.claude` — 仓库根**就是**项目 .claude 目录本身，远程文件无 `.claude/` 前缀（2026-09-18 起此结构）
- remote: `origin = https://github.com/Bigcollegefw/Memory.git`，分支 `main`，**公开**仓库（用户已确认内容可公开）
- 身份: `user.name=Bigcollegefw` / `user.email=2154838055@qq.com` — 已配在 repo 本地；配置丢失按此直接重配，**不再问用户**
- `.gitignore` 排除 `settings.local.json`（本地个人配置不上传）和 `fgui_hierarchy/`（导出器生成物，2026-11-05 起停止跟踪）
- 内容: memory/ skills/ requirements/ + CLAUDE.md + MEMORY.md + fgui_fields.md；工作区即源目录，**跳过 §2 同步**
- `fgui_hierarchy/` 已忽略不入库：拉取后需重跑 FGUIHierarchyExporter 生成最新版；历史旧版在提交 `8b10076`，`git show 8b10076:fgui_hierarchy/<包名>.md` 可找回
- 历史备注: 旧全局备份（config.json + 3 个 skills/*/SKILL.md）在提交 `57589a9`，`git show 57589a9:.claude/<文件>` 可找回

## 1. 定位目标仓库

按顺序判断，找不到就问用户，**别猜路径**：

1. cwd 是 git 仓库（`git rev-parse --is-inside-work-tree` 成功）→ 直接用。
2. 用户点名了仓库（"提交 memory" / "推 mygoto"）→ 档案（§0）里有就直接用；没有才要该仓库本地 clone 的路径。
3. 都不明确 → 问"提交哪个仓库？本地路径？"

`cd` 进去，`git status` 看有无改动；没改动就告诉用户"已是最新"并结束。

## 2.（仅备份仓库）从源目录同步

**只当仓库是"备份/镜像"、真正内容住在别处时才做**（普通项目仓库跳过）：

- 仓库根有 `.sync-source` 文件 → 读里面的源路径。
- 没有 → 问用户源目录在哪，**不写死**。
- 把源目录内容拷进仓库工作区，保持目录结构（如 `cp -r <源>/. <仓库>/`），拷完 `git status --short` 看差异。

## 3. 安全扫描（必做，提交前）

扫已跟踪文件里的密钥/凭据：

```bash
git grep -niE 'AUTH_TOKEN|API_KEY|SECRET|PASSWORD|sk-[A-Za-z0-9]{15}|Bearer '
```

- 命中先对照 §0 档案的"扫描已知误报"白名单，白名单内直接放行。
- 其余命中（尤其 `settings.json` / `.env` / `*.key`）→ **停**，告诉用户哪个文件哪一行，让用户选：
  1. 不传（加进 `.gitignore`）
  2. 脱敏后传（值替换成占位符）
  3. 仅当确认是**私有**仓库且接受风险，才原样传
- **绝不静默把密钥推上去。** 拿不准就回到用户确认。

## 4. 暂存 + commit message

```bash
git add -A && git status --short
```

- 用户给了 message → 用。
- 没给 → 从 diff 概括一条简洁 message（中英均可，如"更新 memory sessions"/"Add hero panel logic"）。

## 5. 提交 + 推送

```bash
git commit -m "<message>"
branch="$(git rev-parse --abbrev-ref HEAD)"
git push origin "$branch"
```

- 没 remote → 问用户 remote 地址再 `git remote add origin <url>`。
- 没 `user.name` / `user.email` → 先按 §0 档案身份直接配在**本地 repo**；档案没有才问用户，**别瞎编**。
- Windows 首推弹凭据管理器 → 让用户登录授权，`timeout` 设大（如 180000ms）。
- `LF will be replaced by CRLF` → Windows 正常提示，忽略。

## 6. 校验

```bash
branch="$(git rev-parse --abbrev-ref HEAD)"
echo "本地: $(git rev-parse HEAD)"
echo "远程: $(git ls-remote origin "$branch" | cut -f1)"
```

两边 hash 一致 = 推送成功。报告：本地/远程 hash、跟踪文件数、本次新增/改动概要。

---

## 约定

- 默认分支 `main`。
- 备份仓库想省去每次手填源目录：在仓库根放个 `.sync-source`（一行写源路径），本 skill 自动读它。不想把本地路径暴露到远程，就把 `.sync-source` 加进 `.gitignore`。
- 同一身份重复用：身份已记录在 §0 档案，缺配置直接按档案配，不再问。
