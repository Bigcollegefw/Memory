---
project: hero_card
date: 2026-08-07
seasons: s7（实现），模式跨赛季通用（s1~s9、s1001 的 setHeroCard/协议结构一致）
description: Card_l 新增 alive 控制器显示马云禄骁魂技能 CD，含 Location 控制器全景分析和闪烁 bug 排查
related_projects:
  - project_hero
  - project_hero_attr
---

# 武将卡面 Card_l (s7，模式跨赛季通用) - 骁魂 alive 控制器 + Location 全景

## 本次任务
给 Card_l 新增「骁魂 CD」显示：马云禄（heroType 51063）的专武技能 61063「骁魂」有复活 CD，CD 存在时设 Card_l 的 alive 控制器为「冷却中」并在 n220 显示倒计时。仅 TROOP_EDIT、FIGHT_DEFEND_TROOP_EDIT 两个编队面板显示，HeroList 不显示。

## 骁魂机制背景
- 马云禄部曲被击败 → 进入骁魂（灵体）状态，部曲仅可移动；CD 默认 4500s（马云禄所在部曲）/ 9000s（非马云禄部曲触发）。进入建筑/补兵清除状态。
- 场景层协议 `c_sync_rebirth_info`（fid 实体级，驱动场景特效/编队 UI），但英雄卡面按 heroType 查不到 Force Entity。
- **卡面用的 CD 走技能 CD 通道**：`c_req_hero_skill_cd`（登录批量）/ `c_up_hero_skill_cd`（增量）→ `heroSkillCdData[heroType][imlType]`，imlType = `IML_REBIRTH_TRIGGER = 3176`（const.lua 注释「马云禄 重生占位」）。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 新增 | s7/module/uifunclib.lua `setHeroCard` 内（约 1554-1584） | 加 `if showRebirth then` 分支：查 `getHeroSkillCd(heroType, 3176)`，有 CD 且 leftSec>0 → alive=1 + n220 倒计时；否则 alive=0。倒计时 ext key=`rebirthTimerNode`，格式 ConvertSecondToHMS，文案 lang 38519 |
| 改 | s7/panel/troop/TroopEdit.lua（4 处 setHeroCard） | params 加 `showRebirth = true` |
| 改 | s7/panel/FightDefendTroopEdit.lua（4 处 setHeroCard） | params 加 `showRebirth = true` |
| 未改（遗留） | s7/panel/hero/HeroList.lua `updateMayunluRebirthCd`（153-189） | 见「已知问题」 |

## 关键决策

### 数据从哪取：技能 CD 通道而非场景实体
- **选了**: 复用 `DATA_CENTER.getHeroSkillCd(heroType, 3176)`，走 `c_req_hero_skill_cd`/`c_up_hero_skill_cd`。
- **原因**: Card_l 是英雄卡面，按 heroType 索引；场景实体 `c_sync_rebirth_info` 是 fid 实体级，HeroList 里没 troop/Force Entity 可反查。技能 CD 本就按 (heroType, imlType) 下发到英雄数据上，和重伤 CD（hurtLeftSec/hurtRecvTime）同属英雄级数据，模式一致。增量推送 `c_up_hero_skill_cd` 内部已 `HOOK.doHook(HeroDataChange)` 自动触发卡面刷新。
- **没选**: 让服务端在 hero sync 里加 rebirthEndTime 新字段——服务端回复「技能 CD 已在武将数据上，c_req_hero_skill_cd」，无需新增协议。

### 用 showRebirth 参数控制显隐（对标 showHurt）
- **选了**: `setHeroCard` 加 `params.showRebirth` 开关，调用方决定是否显示。
- **原因**: 和 `showHurt` 完全对标。HeroList 不传→不显示；两个编队面板传 true→显示。
- **没选**: 在 setHeroCard 内部按 heroType 判断是否马云禄——耦合英雄身份，不通用。

### leftSec > 0 守卫
- `getHeroSkillCd` 在 endTime 已过期但服务端未清理时返回 `(0, 1)`（leftSec=0, hasCD=1）。不加 `leftSec > 0` 会显示一帧「骁魂 00:00」后被倒计时 zeroCallback 立即清零 = 一次性的闪烁。判断写成 `if hasCD == 1 and leftSec > 0 then`。

## 可复用模式

### Card_l 倒计时显示标准写法（抄重伤 Location=2）
```lua
-- 1. 先释放旧定时器（防重复）
tryReleaseTimerNode(heroCard, "xxxTimerNode")
-- 2. 查 CD
local leftSec, hasCD = DATA_CENTER.getHeroSkillCd(heroType, imlType)
-- 3. 设控制器 + 初始文本（不依赖定时器首帧）
if hasCD == 1 and leftSec > 0 then
    heroCard:setControllerIndex("alive", 1)
    heroCard:getWidgetChild("n220"):setTextById(langId, FUNCLIB.ConvertSecondToHMS(leftSec))
    -- 4. 每秒倒计时 + 到期回调复位
    local timerNode
    local timer = UI_FUNCLIB.createCountDownTimer({
        timerLabel = heroCard:getWidgetChild("n220"),
        leftTime = leftSec,
        formatFunc = function(t) return LANGUAGE.getStringById(langId, FUNCLIB.ConvertSecondToHMS(t)) end,
    }, function()
        timerNode:release()
        heroCard:setExtValue("xxxTimerNode", nil)
        heroCard:setControllerIndex("alive", 0)
    end)
    timerNode = TIMER_NODE.createNode(timer)
    heroCard:addChild(timerNode)
    heroCard:setExtValue("xxxTimerNode", timerNode)
else
    heroCard:setControllerIndex("alive", 0)
end
```

### TIMER_NODE 释放机制（base/module/node/timer_node.lua）
`TIMER_NODE.createNode(timer)` 把 `LUA_TIMER.callFre` 句柄包成 node。`release()` 内部会调 `LUA_TIMER.removeCall(self._timer)` 真正停掉底层定时器——所以 `tryReleaseTimerNode` 能可靠停旧定时器，不存在「旧定时器泄漏触发回调」。

## 注意事项
- **n220 文本从不主动清空**：复位只设 alive=0。靠 n221 的 Disp 齿轮（`gear=Disp:alive[冷却中]`）在 alive=0 时整个隐藏 n220，所以脏文本不可见——不要依赖这点之外的去清空文本，但要知道复位路径只切控制器。
- **同一卡同一控制器不要双路径设置**：见「已知问题」。FGUI Disp 齿轮带过渡，控制器值翻转（0→1）会重触发过渡动画。
- **跨赛季同步**：s1/s7/s1001 的 `setHeroCard`、`getHeroSkillCd`、协议结构一致；骁魂功能随马云禄（s7 武将）存在，其他赛季按需同步改动。

## 关联文件
| 角色 | 路径 |
|------|------|
| 卡面渲染核心 | s*/module/uifunclib.lua `setHeroCard` / `tryReleaseTimerNode` |
| 倒计时核心 | base/module/uifunclib.lua `createCountDownTimer` |
| 定时器节点 | base/module/node/timer_node.lua |
| CD 数据源 | s*/module/data/dataCenter.lua `getHeroSkillCd` / `heroSkillCdData` |
| 协议 | s*/common/protocol/hero/c_req_hero_skill_cd.pto / c_up_hero_skill_cd |
| 常量 | s*/common/const.lua `IML_REBIRTH_TRIGGER = 3176` |
| 编队面板 | s*/panel/troop/TroopEdit.lua / s*/panel/FightDefendTroopEdit.lua |
| FGUI 组件 | Common 包 Card_l (`hlyj66`) |

## 已知问题（已核实事实）
- **HeroList 骁魂闪烁**：`HeroList.lua` 本地 `setHeroCard`（line 195）先调 `UI_FUNCLIB.setHeroCard`（无 showRebirth→alive=0，line 1576），再调本地 `updateMayunluRebirthCd`（line 210→alive=1）。每次 `HeroDataChangedLow` 触发 `refreshHeroList` 重渲染时，马云禄卡 alive 经历 0→1，反复重触发 n221 的 Disp 齿轮过渡 = 周期性闪烁（「卡牌显示后闪一次，隔一会又闪」）。只有马云禄卡闪（其他武将 alive 0→0 不变）。TroopEdit/FightDefend 单路径（alive 直接=1，无翻转）不闪。
  - 附带：`updateMayunluRebirthCd` 用 ext key `rebirthCdTimerNode` + `ConvertSecondToMS`，与 `setHeroCard` 的 `rebirthTimerNode` + `ConvertSecondToHMS` 不一致。
  - 附带：HeroList.lua line 205-209 与 211-215 是重复粘贴的 affairBid 代码块。
  - 此函数存在本身也违背「alive 仅在两个编队面板显示」的设计意图。是否删除属项目决策。
