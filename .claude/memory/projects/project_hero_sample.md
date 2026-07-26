---
name: project_hero_sample
description: 拜师系统 (HeroSample) 数据映射与编队互斥逻辑 (s1)
type: project
---

# 拜师系统 HeroSample (s1)

## 核心概念

师徒卡 = 主公卡（实际英雄） ↔ 拜将卡（配置模板），对应关系存于 BS_Hero 表。

```
BS_Hero[1001] = {                          ← 拜将卡 key（赵云-主公的模板）
    Type1 = {HeroType=2031, HeroSoul=42031, ...}  ← 主公卡（男）
    Type2 = {HeroType=2045, HeroSoul=42045, ...}  ← 主公卡（女）
}
```

**主公卡**（2031/2045）和**拜将卡**（1001）都是可上阵的英雄类型。

## 核心文件

| 角色 | 路径 |
|------|------|
| 数据配置（autocode） | `autocode/Season/s1/HeroSample.lua` |
| 模块懒加载声明 | `s1/module/global.lua` → `DATA_HERO_SAMPLE` |
| 拜师 UI 面板 | `s1/panel/heroSample/HeroSample.lua` |
| 编队上阵互斥 | `s1/panel/troop/TroopEdit.lua` |

## 数据映射（HeroSample.lua）

### DataTable 结构

```lua
DataTable = {
    BS_Hero = { Content = { [1001] = {Type1, Type2}, [1002] = {...}, ... } },
    BS_GongMing = { Content = {...} },   -- 功名等级
    BS_Reward = { Content = {...} },     -- 等级奖励
    BS_jifen = { Content = {...} },      -- 积分规则
    BS_Const = { Content = {...} },      -- 常量
    BS_Dailywork = { Content = {...} },  -- 日常
    BS_xianshi = { Content = {...} },    -- 显示
}
```

### `__init__()` 构建的映射表

| 表 | 方向 | 示例 |
|----|------|------|
| `sampleHeroTbl` | heroType → Type数据 | `sampleHeroTbl[2031]` = Type1 data |
| `heroTypeToSampleHType` | heroType → 拜将卡 key | `heroTypeToSampleHType[2031]` = 1001 |

### 关键函数

| 函数 | 输入 | 输出 | 用途 |
|------|------|------|------|
| `isSampleHero(heroType)` | 2031 | Type1 data or nil | 这个 heroType 是不是主公卡？ |
| `getSampleHTypeByHeroType(heroType)` | 2031 | 1001 | 主公卡→拜将卡 |
| `isSampleHType(key)` | 1001 | true/nil | 这个值是不是拜将卡 key？ |
| `getHeroTypesBySampleHType(key)` | 1001 | {2031, 2045} | 拜将卡→主公卡（反查） |
| `getSampleHero(sampleHType, gender)` | 1001, 1 | 2031 | 按性别取主公卡 heroType |
| `getSampleHeroItem(sampleHType, key)` | 1001, "HeroSoul" | 42031 | 取拜将卡关联道具 |

## 编队互斥规则

1. 主公卡和对应拜将卡**不能同时存在于任何编队**（跨编队也不行）
2. **例外**: 拖拽替换同一槽位时放行（主公卡换下拜将卡，或反过来）

### 实现位置

`TroopEdit.lua` → `checkCanClickComDeployHeroCard(heroType, bTips, cbFunc, targetPos)`

- 主公卡上阵 → `getSampleHTypeByHeroType` 拿拜将卡 → `findTFPosByHeroType` 查是否已编队
- 拜将卡上阵 → `getHeroTypesBySampleHType` 拿主公卡列表 → 逐个查
- 替换判断: `fpos == targetPos` 放行 / `fpos ~= targetPos` 拦截
- **跨编队也要拦**: `findTFPosByHeroType` 返回 `(fpos, tpos)`，需同时检查 `tpos ~= curTPos`，只比 fpos 会漏掉"同位置号不同编队"的场景

### 驻防编队与 findPosByHeroType

驻防编队存储在 `TROOP_DATA_MGR._troopObjs[99]`（`COMMON_CONST.AREA_DEF_FIDX = 99`），`findPosByHeroType` 遍历全部 `_troopObjs`，不跳过 pos 99。

- TroopEdit 通过 `findTFPosByHeroType` → `TROOP_DATA_MGR:findPosByHeroType()` 已覆盖驻防
- FightDefendTroopEdit 的 `findTFPosByHeroType` 同样调用 `TROOP_DATA_MGR:findPosByHeroType()`，已覆盖普通编队
- **只要把互斥逻辑加到 FightDefendTroopEdit 的 `checkCanClickComDeployHeroCard` 中，双向互斥就完整了**

注意 `getTroopObjs(bCheck=true)` 会排除 `AREA_DEF_FIDX`，但 `findPosByHeroType` 不区分 → 别用 `getTroopObjs` 做互斥检查。

### `_edit_pos` 陷阱

`_edit_pos` 只在进入编辑模式时赋值，**拖拽过程不更新**。判断替换必须用实际目标位置 `hitPos`:
- Click: `hitPos = self._edit_pos`
- Drag: `hitPos = IDX_2_POS[hitIdx]`

必须在调用 `checkCanClickComDeployHeroCard` **之前**计算 `hitPos` 并作为 `targetPos` 传入。

## 道具关联

主公卡对应的三种道具 ID 来自 BS_Hero 表：

```lua
BS_Hero[1001] = {
    Type1 = {HeroType=2031, HeroSoul=42031, HeroSkillChip=72031, HeroSkill=52031},
}
```

| 字段 | 含义 | Item Kind | 背包使用跳转 |
|------|------|-----------|-------------|
| HeroSoul | 英雄魂道具 | 4 | HeroCamp → DETAIL 页 |
| HeroSkill | 技能书道具 | 26 | HeroCamp → SPECIAL_SKILL_SLOT |
| HeroSkillChip | 技能残卷道具 | 27 | HeroCamp → SPECIAL_SKILL_SLOT |

**重要**: Item 配置表中这些道具的 `HeroId` 必须与主公卡 heroType 一致（如 2031），不能指向拜将卡。否则背包"使用"时会跳转到错误的英雄数据。

## UI 入口

主界面按钮 `btnHeroSample`（`ComMainActivity` 下）→ `PANEL.create(nil, "HERO_SAMPLE")` → [HeroSample.lua](../../Assets/StreamingAssets/script/s1/panel/heroSample/HeroSample.lua)

按钮注册在 `s1/panel/main/MainRightUp.lua` → `getBtnConf()`，由 `SUB_PANEL.clsSubPanel:regBtn()` 自动绑定事件。

### 按钮解锁条件

任务 3007 完成 + 绘英楼建造（模式参考 `updateKZActBtn`/`btnJoinUnion`）：
```lua
local isTaskDone = TASK_DATA_MGR.getInst():getChapterId() > DATA_NEWBIE_TASK.getChapterIdByType(3007)
local isBuildDone = FUNCLIB.checkBuildHerohouse()
```

### 面板模板

继承 `PANEL_FULL_SCREEN.clsPanel`，参考 `s1/panel/banditChallenge/Main.lua` 结构：
- `InitFunc(closeFunc)` → 初始化数据 + 注册事件
- `ReleaseFunc()` → 清理回调
- `getBtnConf()` → 注册面板内按钮

## 主界面 btnBaiShi 红点（方案B 服务端推，2026-07-12）

红点节点：FGUI Main 包 `ButtonBaiShi` 子节点 **`ComRedPoint`**（大写，区别于其它按钮的小写 `comRedPoint`）。

数据源：全局单例 `HERO_SAMPLE_DATA_MGR`（`s1/module/heroSampleDataMgr.lua`，注册在 `s1/module/globalMgrExtraDefinition.lua` 的 `HERO_SAMPLE_DATA` 类型）。
- 监听 `c_sync_hsample_redpoint(tag bool)` → `_redPoint=tag` → 抛 `HOOK.HookType.OnHeroSampleRedPointChange`
- `reqData()` 发 `s_req_hsample_redpoint`（`__init__` 内首拉）；`checkHasRp()` 只 `return _redPoint`
- `MainRightUp:updateHeroSampleBtn`(解锁时)→`updateHeroSampleRP`(读 checkHasRp 刷红点)；regEvents 注册 `OnHeroSampleRedPointChange`→`updateHeroSampleRP`

**消红点**：服务端不自动清，动作后客户端要主动补发 `s_req_hsample_redpoint()`（已加在面板 `c_select_sample_hero` 首次拜师监听末尾）触发服务端重判推回 `false`。

**红点含义**（服务端判定）：从未完成首次拜师（`curSampleHeroType<=0`，未拜师时服务端下发 **-1** 不是 0）或 有可领功名奖励。

> 完整调试过程（方案A客户端算→-1坑→对比 FAME_DATA_MGR→转方案B瘦身）见会话 [hero_sample_2026-07-12_baishi_redpoint.md](../sessions/hero_sample_2026-07-12_baishi_redpoint.md)。

### 政厅/btnPolicy 拜师红点扩展（2026-07-13，方案已制定）

**扩展两处红点，复用同一 DataMgr**：

| 位置 | 文件 | 红点节点路径 | 数据源 |
|------|------|-------------|--------|
| 主界面 btnPolicy | `s1/panel/main/MainUI.lua` → `updatePolicyRp()` | `btnPolicy / RedPoint` | `checkHasRp()` |
| 政厅拜师列表项 | `s1/panel/task/DailyBusiness.lua` → `addHeroSampleItem()` | Policy/ComWork → `RedPoint` | `checkHasRp()` |

**关键点**：
- `DailyBusiness.lua` 的 `clsDailyPanel` 是 Policy 面板的子面板，通过 `widgetPath={"DailyWork"}` 绑定到 `Policy/DailyWork` (t0rc12) 组件
- `listWork` 是 `DailyWork` 的直接子节点 List，item 模板为 `Policy/ComWork` (t0rc14)
- `ComWork` 自带 `Component RedPoint`（大写R），不需要新建节点
- 两处都用 `HERO_SAMPLE_DATA_MGR.getInst():checkHasRp()`，必须在未解锁时短路不调 `getInst()` 防止过早创建 mgr
- 监听从 `HOOK.HookType.OnHeroSampleRedPointChange` 刷新红点
- 消红点：拜师完成/领奖后服务端重推 `false`，已在上次改动中加过 `s_req_hsample_redpoint()` 补发

### Policy 面板 FGUI 绑定关系

`DailyBusiness.lua` → Policy.lua `createSubPanel({widgetPath={"DailyWork"}})` → `_com = Policy/DailyWork(t0rc12)` → `listWork` List → item: `Policy/ComWork(t0rc14)`

**区别于 MainTask 的 DailyTask**：`MainTask.lua` 引用 `DAILY_TASK.clsDailyPanel`（DailyTask.lua），无 `widgetPath`，`_com` = `Task/MainlineTask(e2nz0)`，用的是 `listDaily`。两个 `clsDailyPanel` 不同文件同名。

## 相关会话

- [hero_sample_2026-07-01_troop_mutual_exclusion.md](../sessions/hero_sample_2026-07-01_troop_mutual_exclusion.md) — 编队师徒卡互斥拦截 + 替换放行
- [hero_sample_2026-07-01_btn_hero_sample_mainui.md](../sessions/hero_sample_2026-07-01_btn_hero_sample_mainui.md) — 主界面 btnHeroSample 按钮入口 + MainRightUp 显隐/折叠机制
- [herosample_2026-07-02_item_heroid_mismatch.md](../sessions/herosample_2026-07-02_item_heroid_mismatch.md) — 主公卡道具 HeroId 错配导致背包使用跳转错误英雄
- [herosample_2026-07-02_skill_cost_item_mismatch.md](../sessions/herosample_2026-07-02_skill_cost_item_mismatch.md) — 技能LevelItem消耗道具ID与HeroSample发放道具ID不匹配 + 服务端不回包
- [herosample_2026-07-02_skill_detail_popup.md](../sessions/herosample_2026-07-02_skill_detail_popup.md) — 技能描述弹窗 ComSkillTips 实现（全赛季通用 UI 模式）
- [herosample_2026-07-06_skill_tips_y_drift.md](../sessions/herosample_2026-07-06_skill_tips_y_drift.md) — ComSkillTips Y 轴漂移调试：锚点高度依赖导致窗口变化时偏移
- [hero_sample_2026-07-07_findTFPos_cross_troop_fix.md](../sessions/hero_sample_2026-07-07_findTFPos_cross_troop_fix.md) — 修复 findTFPosByHeroType 只接一个返回值导致跨编队拦截失效
  - [hero_sample_2026-07-12_defend_troop_mutual_exclusion.md](../sessions/hero_sample_2026-07-12_defend_troop_mutual_exclusion.md) — 驻防编队 FightDefendTroopEdit 添加主公卡↔拜将卡互斥拦截
  - [hero_sample_2026-07-12_weapon_icon_wrong_api.md](../sessions/hero_sample_2026-07-12_weapon_icon_wrong_api.md) — 专武图标 API+路径函数双重修复，只改一处资源找不到
  - [hero_sample_2026-07-12_baishi_redpoint.md](../sessions/hero_sample_2026-07-12_baishi_redpoint.md) — 主界面 btnBaiShi 红点：全局 DataMgr 模式 + curSampleHeroType=-1 坑 + 方案A(客户端算)转方案B(服务端推 c_sync_hsample_redpoint) + 动作后补发 s_req 清红点
  - [hero_sample_2026-07-13_policy_redpoint_plan.md](../sessions/hero_sample_2026-07-13_policy_redpoint_plan.md) — 政厅拜师列表项 + MainUI btnPolicy 红点方案：FGUI 绑定分析 + 复用 btnBaiShi DataMgr 模式（待确认后实施）
  - [hero_sample_2026-07-13_weapon_preview_popup.md](../sessions/hero_sample_2026-07-13_weapon_preview_popup.md) — 专武点击复用 n105 弹窗预览：showWeaponTips + 静态 Lv.1 无宝石
  - [herosample_2026-07-15_comskilltips_fixed_height.md](../sessions/herosample_2026-07-15_comskilltips_fixed_height.md) — ComSkillTips 固定 vs 动态高度根因：n8 TextField 的 Auto Size → Height 设置
  - [hero_sample_2026-07-17_player_name_on_card.md](../sessions/hero_sample_2026-07-17_player_name_on_card.md) — 主公卡 Card_l 显示玩家名替代"主公" + WarMail 透传 playerName

## 配置表联动陷阱

**Skill.LevelItem 和 HeroSample BS_Hero 的道具 ID 需要人工保持一致，无自动校验。**

主公卡技能(如 6020)的 LevelItem 配置引用的是拜将卡的 HeroSkill 道具(如 51006)，而 HeroSample 发放的是主公卡的 HeroSkill 道具(如 52034)。两者 ID 不同，导致背包使用道具后 upgrade 面板查询消耗道具时持有量=0。

| 配置位置 | 拜将卡路径 | 主公卡路径 |
|----------|-----------|-----------|
| BS_Hero 道具发放 | - | Type1.HeroSkill=**52034** |
| Skill LevelItem[0] | {[**51006**]=1} | — (应该配 {[52034]=1}) |
| Item HeroId | 1006 | 2034 |

**排查清单**: 新加主公卡时，检查 Skill 表的 LevelItem 是否引用正确的道具 ID。

## upgrade.lua 初始化时序陷阱

`HeroSkill:InitFunc` 先用第1个技能初始化 upgrade logic，再模拟点击目标槽位切换到实际技能：

```
InitFunc(heroInfo, slotIdx=4)
  ├ self._skillType = getSkillBySkillIdx(heroType, 1)  ← 永远是第1个技能
  ├ switchLogicObj → upgrade:init(heroType, 技能1)     ← 第1次 updateBaseInfo
  └ updatePanel → skill04:callTouchUpFunc()            ← 第2次 updateBaseInfo (目标技能)
```

**debug 时在 `updateBaseInfo` 加 print，会先打出第1个技能的消耗(而非目标技能)**。

## 武器图标 API/路径配对（必读）

`DATA_BASE_WEAPON` 的查询 API 和 `UI_FUNCLIB` 的路径函数是**一一配对的**，换了 API 必须换路径函数，否则资源路径不对。

| 查询 API | Icon 范围 | 配对路径函数 | 目录 |
|----------|-----------|-------------|------|
| `getCommonWeaponInfoByHeroType` | 1~15 | `getHeroWeaponIconPath` | `heroweapon/icon/` |
| `getBlueprintInfoByHeroType` | 1001+ | `getSpWeaponIconPath` | `heroweapon/spweapon/icon/` |

参考 `HeroDetail.lua` L188-209：有专武(SpWeapon=1)用 `getBlueprintInfoByHeroType`+`getSpWeaponIconPath`，无专武(SpWeapon=0)用 `getCommonWeaponInfoByHeroType`+`getHeroWeaponIconPath`。

## HeroSample 面板 FGUI 组件

| 组件 | FGUI ID | 用途 |
|------|---------|------|
| HeroSample 面板 | `supz1n` | 主面板，ctrl: `c1`[未拜师,拜师后] `skillsdetail`[隐藏,显示] |
| ComSkillTips | `oaqu1q` (n105) | 技能描述浮窗（预置），ctrl: `skillStrength`[紫,橙] `skilltype`[主动,被动,...] `jewelSetNum`[0,1,2] `attk`[不是,是] |
| ComSkillItem | `mdwog` | listSkill 列表项，内含 `comSkill` |
| ComWeaponNew | `k2qw4` (n49) | 武器展示，ctrl: `State` `SpWeapon` `jewelSetNum` |
| ComAttrBase | `k2qw2` | 属性列表项，ctrl: `Attr`[武力,智力,...] `IfBest` |
| ComHeroType1 | `k2qw3` | 兵种列，ctrl: `Type`[盾,弓,骑] `Grade`[S,A,B,C] |

## ComSkillTips 弹窗动态高度 (FGUI Auto Size)

弹窗高度是否随描述文本长度动态变化，**完全由 FGUI 编辑器中 n8 TextField 的 "Auto Size → Height" 设置决定**，Lua 代码层无差异。

| n8 Auto Size → Height | 效果 |
|------------------------|------|
| 勾选 | 描述长 → n8 变高 → 父容器跟随 → `getHeight()` 返回动态值 |
| 未勾选 | n8 高度固定 → 文字溢出被裁切 → 弹窗高度不变 |

`ensureBoundsCorrect()` 只是重新计算包围盒让 `getHeight()` 准确，它不会改变子节点的 Auto Size 行为。两者是独立的 FGUI 机制。

完整链: n8 Auto Size ✓ → 父容器 Auto Size / Relations ✓ → ComSkillTips 根跟随 ✓ → Lua `getHeight()` 动态。

> 调试会话: [herosample_2026-07-15_comskilltips_fixed_height.md](../sessions/herosample_2026-07-15_comskilltips_fixed_height.md)

## 觉醒技能解锁协议

- 客户端发送: `for_caller.s_unlock_awaked_skill(heroType)` (协议1074)
- 服务端应回: `c_req_up_hero_skill` (upgrade.lua:31 注册) 或 `c_unlock_awaked_skill`
- **已知问题**: 主公卡 heroType (如 2036) 调用此协议，服务端可能不支持，不回任何包
- `c_unlock_awaked_skill(heroType, skillType, ret)` 协议存在于所有赛季 netpconf，但全代码库无 Lua 注册监听

## bDefault 标记与数据源区分（2026-07-16）

### `bDefault` 是什么

`bDefault` **不是服务端字段**，是客户端 `heroDataMgr.lua:145` 在 `getHeroDefaultInfo()` 里写死的 `bDefault = true`。

```
DATA_CENTER.getHeroInfo(heroType) → 服务端真实数据（bDefault = nil，即玩家拥有）
                                   → nil → fallback: getHeroDefaultInfo()（bDefault = true，占位假数据）
```

### 两个核心数据源

| 数据源 | 返回什么 | 典型使用 |
|--------|----------|----------|
| `DATA_HERO_BASE.getAllUserHero()` | 本赛季**全量**英雄配置 | SpWeaponUnlockList、武器库 |
| `DATA_CENTER.getAllHeroData()` | 玩家**已拥有**的英雄 | HeroWeaponDetail/comWeaponListSim、英雄列表 |

**排查列表显示差异时，先确认用的是哪个数据源**。一个走全量表需要手动过滤未拥有，一个只走拥有数据天然不需过滤。

### 主公卡过滤模式

任何用 `getAllUserHero()` 遍历全量表的场景，要屏蔽未拥有的主公卡：

```lua
if DATA_HERO_BASE.isSampleHero(heroType) and heroInfo.bDefault then
    -- 跳过：未拥有的主公卡
end
```

`bDefault = true` → 未拥有 → 屏蔽；`bDefault = nil` → 已拥有（拜师后获得）→ 保留。

> 会话: [hero_sample_2026-07-16_weapon_list_sample_filter.md](../sessions/hero_sample_2026-07-16_weapon_list_sample_filter.md)

## 主公卡名字覆盖（Card_l 显示玩家名替代"主公"）

### 核心函数

`setHeroCardBase`（`uifunclib.lua` L1279）是 `Card_l` 组件设置名字的唯一切入点。

### 统一模式

```lua
-- 先按配置表设置（默认值）
heroCard:getWidgetChild("txt_HeroNameS2"):setTextById(baseInfo.Name)

-- 主公卡覆盖为玩家名
if DATA_HERO_BASE.isSampleHero(heroType) then
    local playerName = (params and params.playerName) or DATA_CENTER.getUserName()
    heroCard:getWidgetChild("txt_HeroNameS2"):setText(playerName)
end
```

### warMail 透传链

战报中展示别人主公卡时，需要从顶层（`forceInfo.userName`）层层透传 `playerName`：

```
WarMailDetail:setListHero(forceInfo.userName)
  → setHeroBuffInfo(..., playerName)
    → WARMAIL_LIB.setHeroCard(..., {playerName = args.playerName})
      → UI_FUNCLIB.setHeroCard(heroCard, heroInfo, {playerName = ...})
        → setHeroCardBase(heroCard, baseInfo, heroType, params)
          → params.playerName 读取
```

**透传规则**: 每个链路节点在 params/args 中加 `playerName` 字段，不在 heroInfo 中。

### WarMail 三个面板

| 面板 | 文件 | 渲染路径 |
|------|------|----------|
| WarMailDetail | `s1/panel/warMail/WarMailDetail.lua` | `setListHero` → `setHeroBuffInfo` → `setHeroCard` |
| WarMailMainNew | `s1/panel/warMail/WarMailMainNew.lua` | `showContent`/`showSCntChange` → `setHeroIconWithAni`（头像，不走 Card_l）|
| WarMailShare | `s1/panel/warMail/WarMailShare.lua` | `updateWarMailDetail` → 各 renderer（自维护） |

> 会话: [hero_sample_2026-07-17_player_name_on_card.md](../sessions/hero_sample_2026-07-17_player_name_on_card.md)
