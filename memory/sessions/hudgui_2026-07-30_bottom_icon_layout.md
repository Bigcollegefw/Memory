---
project: hudgui
date: 2026-07-30
seasons: s1~s9, s1001 通用（底部图标机制），改动落在 s9
description: 部队头顶底部图标多行换行布局 + setXY/.x 重叠坑修复 + 部队状态图标(HIDE_TAG/许褚裸衣buff)数据来源调研
related_projects:
  - project_hudgui
---

# 部队头顶底部图标 — 多行换行 + 状态图标数据来源 (s1~s9 通用, s9 落地)

## 本次任务
1. 落地：s9 `entityInfoIcon.lua` 底部图标 `updateBottomIcons` 改多行换行(超4个往下排)
2. 修复：换行后免战图标与普通图标重叠(setXY vs .x)
3. 调研：部队状态图标数据来源(树林 HIDE_TAG / 许褚裸衣血战 buff) + 武将技能 vs 战意技体系梳理

## 改动文件
| 操作 | 文件 | 说明 |
|------|------|------|
| 改 | s9/module/sceneUI/entityInfoIcon.lua | `clsTroopInfoHud:updateBottomIcons` 改多行换行 + 修 setXY/.x 重叠 |

## 关键决策

### 1. 底部图标换行布局
- 原 `updateBottomIcons` 是单行水平居中。改成每行 `maxPerRow=4`，超出换行往下排
- 算法：收集免战图标 + `_bottomIcons` → 按 `STATE_ICON_CONFIG.order` 排序 → 按行分配(前4个第一行) → 每行独立水平居中 → 换行 `y = -row*rowStep`
- **坐标锚点**：`HImage.x` 是**图标中心点**(shader 推导：单位quad × rect.zw 后 + rect.xy，rect.xy 为中心)。居中公式 `startX = -rowWidth/2 + halfW`，**halfW 必须保留**(之前误判 x 是左边缘建议去掉 halfW，是错的)

### 2. setXY vs .x 重叠坑(核心 bug)
- 免战图标 `_owner._warFreeHud` 是 **lua 包装对象**(clsWarFreeHud 实例，print 显示 `table:0x...`，无 getWidth/scale=nil)，设位置必须 `setXY(x,y)`
- 普通图标 `_bottomIcons[k]` 是 **裸 HudGui.HImage**(`createHudImage` 返回，print 显示 `HudGui.HImage`，有 getWidth=26/scale=1)，用 `.x/.y` 直接赋字段
- 换行方案若统一用 `item.icon.x=` → 免战位置不生效(只改了 lua 字段，图标停居中) → 与普通图标重叠
- **修复**：收集免战时标 `isFreeWar=true`，布局时分流 `if isFreeWar then icon:setXY(px,py) else icon.x=px; icon.y=py end`
- 原版 s8 `updateBottomIcons` 本就区别对待(免战 setXY + 普通 .x)，合并布局算法时漏了这层才出 bug

## 武将技能 vs 战意技体系(重要区分)
| 维度 | 武将技能 hero skill | 战意技 per_skill(新体系) |
|------|------|------|
| 配置 | Skill.lua (`DATA_SKILL.getSkillInfoByType`) | ShipRageSkill.lua (`DATA_SHIP_RAGE_SKILL`) |
| 归属 | 绑 heroType (`getSkillByHeroType`) | 绑部队 slot，可装卸，按军衔解锁 |
| 释放 | 服务端按条件自动(startRound/cd) | 玩家主动，消耗怒气 |
| 下发 | `c_sync_force_skill_eff`(仅特效) | `c_sync_per_skill_info`(释放状态) |
| skillType 例 | 许褚折冲左右 2430 / 刘备 20351 / 曹操 20651 | IMM_HAMR / DEAD_BUFF=24000 / FAST_GIDDY |
- 许褚"折冲左右"(skillType=2430, `norEff.cd=120`, `startRound=12`)是**武将技能**，不是战意技

## 部队状态图标数据来源

### HIDE_TAG(树林隐蔽) — 已有链路
- 协议 `c_sync_force_hide {entityId, hideTag}` → `for_maker.c_sync_force_hide=onSyncForceHide`(force.lua) → `entity._hideTag` → `_troopUserNameUI:onSyncForceHide` → `clsTroopInfoHud:updateHideTag` → `createBottomIcon(HIDE_TAG)`
- 进入树林的隐蔽由**服务端判定**下发，不是客户端 isHighLand 本地算
- 易混：`_hideTag`(树林隐蔽, 草丛图标 icon_cao.png, 底部) ≠ `_fhideTag`(伏兵隐身技能, 走 c_update_fhide, 右上角图标 + 模型半透明)

### 武将技能 buff 下发协议(许褚参考用)
- `c_sync_fflash_buff_info`(曹操大招) `{eid, skillType, endTime}` — 武将技能 buff，**只有生效结束时间无 CD**；客户端 `_flashBuffEndTime` → `updateAwakenSkillEff`(曹操光环特效专用，**许褚不可复用**)
- `c_sync_kx_buff`(控弦士) `{eid, buffCnt}` — 兵种 buff 数量
- `c_sync_force_trap_buff` — 陷阱 buff
- `c_sync_fattrange_eff` — 孙权龙 buff 特效
- 现有协议都**没有"生效+CD 两态"完整下发**，许褚需新增

### 许褚裸衣血战 buff 图标方案(待实现，协议未定)
- 需求：生效中彩色 / 冷却中灰色扫光(CD=120秒, 无数字)，位置类似 HIDE_TAG 底部图标列
- 数据缺口：冷却 CD 数据现有协议都不下发
- 建议新协议 `c_sync_force_luoyi {eid, state(0隐/1生效/2冷却), endSec, durSec}`
  - 字段格式参考 `c_sync_fflash_buff_info`(eid+skillType+时间)，但**独立协议 + 独立客户端处理**，不蹭曹操的
  - state=1 生效彩色；state=2 冷却扫光(endSec=CD结束时间戳, durSec=120)；state=0 隐藏
- 扫光实现：HUD 用 `createHudProgressBar`(HProgressBar.cs `setProgress`，见 HProgressBar.cs:54 缩宽+UV) + `createProgressBarTimer(isAntiBar=true)` 驱动
- 和服务端沟通：先问裸衣生效是否已走 `c_sync_fflash_buff_info`(skillType=2430)，冷却数据缺失需补

## 注意事项
- `project_hudgui.md`(2026-07-30 建)原本**没挂入 MEMORY.md 索引**，本次补上
- `clsFightIconHud:updateBottomIcons` 是战斗版另一套(s8 约 1842 行，posY=-95)，若也要换行需同步改(同样 setXY/.x 坑)
- s8/s9 底部图标比 s1 多 SWAMP/JUNGLE_SPEED/CAMP_SUPPLY 三种(BOTTOM_ICON_TYPE 4/5/6)
- HIDE_TAG 的 `updateHighLand` 在 s1 被整段注释(本地树林判定 isHighLand 关闭)，但 HIDE_TAG 走服务端协议不受影响

## 关联文件
| 角色 | 路径 |
|------|------|
| 底部图标机制 | {sN}/module/sceneUI/entityInfoIcon.lua (clsTroopInfoHud) |
| 部队实体 | {sN}/module/scene/entity/force.lua (onSyncForceHide / onSyncPerSkillInfo 等) |
| HUD 框架 C# | Assets/csharp/external/HudGui/HImage.cs / HProgressBar.cs |
| 协议 | {sN}/common/protocol/force/c_sync_force_hide.pto / c_sync_fflash_buff_info.pto |
| 进度条工具 | base/module/uifunclib.lua:createProgressBarTimer(:59) / createHudProgressBar(:2103) |

## 后续工作
- [ ] 许褚裸衣 buff：等服务端确认数据通道 + 协议字段后落地(生效图标 + 冷却扫光)
- [ ] `clsFightIconHud:updateBottomIcons` 战斗版是否同步换行
- [ ] 确认许褚折冲左右上线赛季范围(SeasonFeature 提示许褚是特定赛季武将)
