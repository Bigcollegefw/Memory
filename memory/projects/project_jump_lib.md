---
project: jump_lib
seasons: 全赛季通用（每赛季 module/jumpLibrary.lua 一份，结构一致）
---

# 跳转系统 JUMP_LIB (module/jumpLibrary.lua)

统一跳转入口，策划配表与各面板共用。核心认知：**cidx 是"用哪种方式跳"，不是"打开哪个界面"**。

## 分发机制
```
JUMP_LIB.jump(cidx, ...)
  → CIDX_TO_FIDX[cidx]   -- CONST.JUMP 常量 → 内部函数号 FIDX（jumpLibrary.lua 961 行起）
  → conf[FIDX](...)      -- 函数表（891 行起，带中文注释）
```
- `CONST.JUMP.*` 定义在 `s*/module/const.lua` 的 JUMP 表
- conf 分两类：各玩法**专用函数**（内部封装场景切换/3D场景时序/面板打开）+ 唯一**通用 openPanel**
- ⚠️ CIDX_TO_FIDX 右侧数值是 conf 表下标（FIDX），**不是 cidx**，两者数值大多不同（如 UNION cidx=10 → FIDX=17）

## 常用 cidx（s8 数值，其余赛季以 const.lua 为准）
| cidx | 常量 | 行为 |
|------|------|------|
| 18 | OPEN_PANEL | `openPanel(pName,...) → PANEL.create(nil,pName,...)` 通用打开，params 透传 |
| 20 | HERO_DETAIL | `jumpToHeroDetail → PANEL_HERO_CAMP.show(TYPE.MY,{heroType,cb,cb,true,true})`；HeroCamp.lua:615 先建 3D 英雄场景、等加载回调才建面板、退出清模型，无法用 OPEN_PANEL 表达 |
| 21 | HERO_SKILL | 同上 + switchPage(SKILL) |
| 10 | UNION | jumpToUnionPanel：无联盟跳加入联盟，条件不满足弹提示 |
| 19 | INNER_RESGRD_MAXLEV / 15 INNER_RESGRD / 22 MINLEV | 内城资源地跳转（最大/指定/最低等级） |
| 2 / 17 | INNERBUILD_BTYPE / _MINLEV | 跳建筑（按类型 / 同类型选最低等级） |
| 13 | ACT | jumpToAct 跳活动 |
| 12 | TXT_COORD | 坐标文本跳转 |

配表实例（autocode/CultivateGuide.lua Jumps sheet）：cidx=18+{"POLICY"} 政令、cidx=18+{"HERO_RESONANCE"} 武将共鸣、cidx=2+{39,nil,true} 兵种建筑、cidx=17+{{25,26,28},nil,true} 多类型最低等级建筑。

## 武将类 cidx 的 relativeHero 通道
调用方（如 CultivationGuide）自定义 `HERO_JUMP_CIDX={HERO_DETAIL,HERO_SKILL}` 命中时：**params 整体丢弃**，实参传运行时选出的推荐武将 relativeHero（如"武器等级最低武将"/"首个编队主公"）。给武将类 cidx 配 params 无效。

## 选型规则
| 目标打开方式 | 用法 |
|---|---|
| 复杂流程（3D场景/跨场景/带回调）且 conf 已有专用函数 | 对应专用 cidx |
| 单纯 `PANEL.create(nil, 名字, ...)` | OPEN_PANEL，params = 名字 + create 其余实参 |
| 跳武将且要传推荐武将 | HERO_DETAIL/HERO_SKILL，参数走 relativeHero |

判别方法：扫 jumpLibrary.lua conf 表（891 行起）注释，**有专用函数优先用，没有用 OPEN_PANEL 兜底**——前提目标面板 InitFunc 参数与 params 一一对应。

## 相关会话
- [cultivation_guide_2026-08-20_occ_rank_jump.md](../sessions/cultivation_guide_2026-08-20_occ_rank_jump.md) — OPEN_PANEL 透传实例（跳 RANK 带 state+occLev）+ HERO_DETAIL vs OPEN_PANEL 区别
- dressup_2026-08-12_champion_medal_22003.md（DressUp 项目的另一套 tab 定位跳转，非 JUMP_LIB）
