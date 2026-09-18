---
name: project_hero_card
description: 武将卡面 Card_l 组件控制器体系、setHeroCard 渲染流程、Location/alive 状态机 (s1~s9、s1001 通用)
type: project
---

# 武将卡面 Card_l (s1~s9、s1001 通用)

## 是什么
Card_l 是 `Common` 包（id `hlyj66`）里的武将卡面组件，全项目几乎所有「武将卡」都用它：HeroList 列表、各 TroopEdit 编队槽、HeroCamp、HeroSample 等。通过 `UI_FUNCLIB.setHeroCard(heroCard, heroInfo, params)` 统一渲染。

## 核心文件
| 角色 | 路径 |
|:--|:--|
| 渲染核心 | `s*/module/uifunclib.lua` `setHeroCard` / `setHeroCardBase` / `tryReleaseTimerNode` |
| 倒计时核心 | `base/module/uifunclib.lua` `createCountDownTimer` |
| 定时器节点 | `base/module/node/timer_node.lua`（release 会停底层 LUA_TIMER） |
| FGUI 组件 | `Common` 包 `Card_l` (`hlyj66`)；短卡变体 `Card_l(short)` |
| 各使用方面板 | `s*/panel/hero/HeroList.lua`、`s*/panel/troop/TroopEdit.lua`、`s*/panel/FightDefendTroopEdit.lua` 等 |

## Card_l 控制器全景（Common 包，截至 s7）
`Grade` `Zhaomu` `Select` `Level` `Belong` `detail` `TavernItem` `Location` `ShowPower` `IsACT` `wake` `Stype` `HeroType` `PanelDiff` `resonance` `Seek` `isHave` `soldierGrade` `season` `SkillLevel` `WeaponLevel` `Pinjie` `Recommend` `alive` `area`

### Location 控制器状态机（13 态）
FGUI 状态名顺序：`[未上阵, 主城, 重伤, 连营, 城池, 关隘, 在外, 破贼平寇, 乌巢之战, 征兵中, 守城部队, 奇门遁甲, 内政]`（index 0~12）

**setHeroCard 内部设置（uifunclib.lua，按优先级）**：
| 值 | 条件 |
|:--|:--|
| 2 | `showHurt and FUNCLIB.isHeroHurt(heroType)`（重伤，最高优先，带倒计时 txtLocation） |
| 1 | `troop:isInCity()` 主城 |
| 6 | `troop:isInDrill()` 演练（带倒计时） / 或兜底「其他有 troop」 |
| 4 | `troop:isInCityFound()` 城池开拓 |
| 5 | `troop:isInGateFound()` 关隘开拓 |
| 0 | 无 troop（空闲） |
| **10** | `troop:isDefendTroop()` → **无条件覆盖**（在所有 troop 判断之后，驻防） |

**调用方在 setHeroCard 之后再覆盖**（覆盖优先级最高，会盖掉上面的值，含驻防 10）：
| 面板 | 值 | 条件 |
|:--|:--|:--|
| HeroList | 12 | 有 affairBid（政务） |
| BanditTroopEdit | 7 | troop 存在 |
| ArenaTroopEdit | 7 | troop 存在 |
| WuChaoTroopEdit | 8 | tpos 存在 |
| MysticDoorTroopEdit | 11 | fpos 存在 |

> 含义：编队类面板里某英雄若是驻防部队，setHeroCard 内部先设 10，但该面板的覆盖（7/8/11）会把 10 盖掉。

### alive 控制器（2 态）`[已冷却, 冷却中]`
- s7 起新增。用于显示马云禄「骁魂」技能复活 CD。
- n221（Group，含 n220 TextField + n222 Image）绑 `gear=Disp:alive[冷却中]` → **只有 alive=1 时 n221 可见**。
- 由 `setHeroCard` 的 `params.showRebirth` 开关控制（对标 `showHurt`）。仅 TROOP_EDIT / FIGHT_DEFEND_TROOP_EDIT 传 true。
- 数据源：`DATA_CENTER.getHeroSkillCd(heroType, IML_REBIRTH_TRIGGER=3176)`，走技能 CD 协议（`c_req_hero_skill_cd` / `c_up_hero_skill_cd`）。

## setHeroCard 的 params 开关约定
调用方用 params 控制显隐，核心渲染函数不耦合具体英雄/场景：
| 参数 | 作用 |
|:--|:--|
| `showHurt` | 显示重伤 Location=2 + 倒计时 |
| `showRebirth` | 显示骁魂 alive=1 + n220 倒计时（s7+） |
| `troop` | 传入 troop 对象决定 Location（不传则 Location=0） |
| `sKind` | 兵种类型，设 HeroType/soldierGrade |
| `showTalent`/`hideGrade`/`isHalfMask`/`checkRecommend`/`noEff` 等 | 其他显隐开关 |

## 倒计时显示三件套（重伤/演练/骁魂通用）
1. `tryReleaseTimerNode(heroCard, "xxxTimerNode")` 释放旧定时器
2. 设控制器 + 初始文本（setTextById，不依赖定时器首帧）
3. `createCountDownTimer` 每秒刷文本 + zeroCallback 复位控制器
ext key 命名：`hurtTimerNode` / `drillTimerNode` / `rebirthTimerNode`。

## 设计要点 / 踩坑
- **同一控制器不要双路径设置**：FGUI Disp 齿轮带过渡，控制器值翻转（如 0→1）会重触发过渡动画 → 周期性闪烁。setHeroCard 内单路径设值最稳。
- **getHeroSkillCd 边界**：endTime 已过期但服务端未清理时返回 `(0, 1)`（leftSec=0, hasCD=1）。判断要带 `leftSec > 0`，否则显示一帧「00:00」后被 zeroCallback 清零 = 闪一下。
- **对象池复用**：Card_l 跨面板各自有独立 GList 池，不跨面板共享；但同面板内虚拟列表滚动会复用卡，复位控制器（设 0）必须显式做，不能依赖 FGUI 默认值。
- **n220 文本不主动清空**，靠 n221 的 Disp 齿轮在 alive=0 时整组隐藏。

## 相关会话
- [hero_card_2026-08-07_rebirth_alive_cd.md](../sessions/hero_card_2026-08-07_rebirth_alive_cd.md) — 骁魂 alive 控制器实现 + Location 全景 + HeroList 闪烁排查