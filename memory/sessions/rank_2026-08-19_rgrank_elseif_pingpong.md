---
project: rank
date: 2026-08-19
seasons: s1~s9, s1001（elseif 已全赛季删除）
description: 修复点 7 级资源地跳首占榜后 rgrank 协议 7↔6 无限乒乓——删除回包 elseif"乱序同步"分支
related_projects:
  - project_rank
  - project_resGround
---

# 排行榜首占榜 (s1~s9, s1001) - rgrank 回包 elseif 乱序同步乒乓修复

## 本次任务
点击 7 级资源地跳转首占榜（环境：全服无人首占，rglev 回包 maxLev=0），`c_req_firocc_rgrank` 7↔6 无限循环请求。定位为"rglev clamp 补发制造双请求并发 + 原版 elseif 乱序同步分支放大成乒乓"，删除 elseif 分支根治。

## 根因链（完整时序）
前提：全服没人首占过 → `c_req_firocc_rglev` 回包 maxLev=0、`c_req_firocc_rgrank` 回包 maxOccLev=0。

1. `InitFunc(99999, 7)`: `setOccLev(7)` → `_occLev=7`（副作用 `_occMaxLev` 顶到 6）
2. 发 rglev；模拟点击首占 tab（`_rglevReady=false` 跳过定位）→ `switchShowType` → **发 A(7)**
3. rglev 回包: `7 > maxLev+1 (0+1)` → clamp `tarLev=0` → `setOccLev(0)` 被 OCC_MIN_DISPLAY_LV 顶成 `_occLev=6` → bClamped 补发 **B(6)**
4. **7 和 6 两个请求同时在飞**（火种：clamp 补发时旧请求 A 还在飞）
5. 回声 A(7) 到：`7 ≠ 6` → elseif `7 <= _occMaxLev+1 (7)` 通过 → `setOccLev(7)` + 发 C(7)
6. 回声 B(6) 到：`6 ≠ 7` → elseif 通过 → `setOccLev(6)` + 发 D(6) → 无限乒乓

**乒乓维持条件**：两个不同 lev 请求同时在飞时，任一回包到达时必然 `lev ≠ _occLev`（另一个回包刚翻转过它），elseif"纠正+重发"每次注入新请求，火焰不灭。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改（用户中间方案） | `s8/panel/Rank/Rank.lua` rgrank 回包 elseif | 界检查 `lev <= _occMaxLev + 1` 删 `+1`，验证可挡 7↔6 这组 |
| 改（最终） | `s8/panel/Rank/Rank.lua:383-400` | 删除整个 elseif 分支，只留 `if lev == self._occLev`，过期回声（lev≠_occLev）直接丢弃 |
| 改（用户同步） | `s1~s7/s9/s1001` 各自的 `panel/Rank/Rank.lua` | rgrank 回包同步删除 elseif 分支，改动与 s8 一致（grep 核实 10 个赛季零残留） |
| 删（用户） | `s8/panel/Rank/Rank.lua` 两处调试 print | rgrank 回包内 + switchShowType 内，验证通过后已清理，当前代码干净 |

## 关键决策

### 删除 elseif 而非保留界检查
- **选了**: 删掉整个 elseif"乱序同步"分支（`setOccLev(lev)` + `switchShowType()` 重发）
- **原因**: 回包 `lev` 是**请求回声**（发什么回什么，用途是乱序匹配），不是服务端状态。`lev ≠ _occLev` 的唯一解释是旧请求迟到回声——"同步回去+重发"= 让旧回声劫持当前状态。任何"两个不同 lev 请求同时在飞"（如 maxLev=8 时快速连点 7/8 页签）都会乒乓；界检查只挡数值超界，挡不住两个合法值互打
- **没选**: 保留 `lev <= self._occMaxLev` 界检查（用户先验证的中间方案——挡住 7>6 这组，但并发合法 lev 场景仍会乒乓）

### 原版 elseif 的设计意图误判（为什么 s1~s7 线上没炸）
原作者把"乱序匹配用的回声字段"误当"需要同步的服务端状态"，预设了"客户端不知道自己发了什么"的场景——该场景不存在（`switchShowType` 发的永远是当时的 `_occLev`）。正常网速回包毫秒级到达，"回包前状态又变"几乎不发生，elseif 一辈子不执行；**它是只在高延迟/快操作下才苏醒的埋雷**。8-17 加的 clamp 补发首次制造了"双请求并发"，踩中它。

## 弱网结论（用户追问，已分析）
- **删除后弱网严格更稳**：延迟/乱序正是"回声该被丢弃"的场景，丢弃语义天然正确
- 乱序（后发的先到）: 新回声渲染、旧回声丢弃，完全正确；原版反而被迟到的旧回声拉回旧状态
- 回包彻底丢失（断线级）: 删前删后行为一致（elseif 只有收到回包才执行），界面停旧数据无重试是协议层无超时重传的既有设计，非本次引入
- 唯一可感知差异：快速切换时中间级旧数据不再闪一下（原版先显示旧等级再跳新等级），体验提升

## 注意事项
- rglev clamp 补发（`bClamped → switchShowType`，rglev 回包 196-213 行）是"双请求并发"的制造者，本次保留未动——删除 elseif 后该场景收敛（A 丢弃、B 渲染）
- elseif 原版 s1~s9+s1001 都有，已全赛季删除（用户同步改的；grep `elseif lev <= self._occMaxLev` 全库零匹配，`if lev == self._occLev` 10 个赛季全在）
- `_occMaxLev` 的下限保护（OCC_MIN_DISPLAY_LV=6，setOccLev 副作用 + rgrank 回包 math.max）会让"全服无人首占"时 `_occMaxLev=6`、页签开到 7——这是页签显示下限的既有设计，不是 bug

## 可复用模式
### 回声字段的处理原则
req 类协议回包中的"请求参数原样返回"字段（如 rgrank 的 lev）只用于**乱序匹配**：与当前意图一致 → 处理；不一致 → **丢弃**。绝不"以回包为准同步客户端状态再重发"——那会让旧回声劫持当前状态，多请求并发时形成自维持乒乓。

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | `s8/panel/Rank/Rank.lua`（rgrank 回包 383-400） |
| clamp 补发（未动） | `s8/panel/Rank/Rank.lua`（rglev 回包 196-213） |
| 首占协议 | `s_req_firocc_rgrank(lev)` → `c_req_firocc_rgrank(lev, selfInfo, rankList, maxOccLev)` |

## 前置会话
- [resGround_2026-08-17_occ_rank_button.md](resGround_2026-08-17_occ_rank_button.md) — 其坑3 的界检查方案本次升级为删除分支
