---
project: hudgui
date: 2026-08-12
seasons: s8（实现），模式 s8/s9+ 通用
description: 部队头顶技能CD图标（生效彩色/冷却扫光）——协议时序坑 + A1字段缓存范式 + conf懒加载
related_projects:
  - project_hudgui
---

# HUD 部队头顶技能CD图标 (s8) - 许褚/典韦/郭嘉专武冷却图标

## 本次任务
部队头顶头像下方增加专武技能 CD 图标：生效中彩色，冷却中置灰 + 遮罩从左往右扫减（不显示数字）。覆盖许褚(2430)/典韦(61025)/郭嘉(2026)。

## 改动文件（均已核实为当前代码状态）
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 新增协议 | s8/common/protocol/force/c_sync_force_show_cd_info.pto | skillInfoList 子表含 {heroType,skillType,imlType,active,cdEndTime} |
| 改 | s8/module/scene/entity/force.lua | onSyncForceShowCdInfo(:5692) 协议入口 + updateSkillCdInfos(:5703) apply + doAsyncTask(:626) 补刷 + for_maker 注册(:5954) |
| 改 | s8/module/sceneUI/entityInfoIcon.lua | SKILL_CD_ICON_CONF(:355) + getSkillCdByIml(:379)/getSkillCd(:406) + troop/fight 两套 hud 的 updateSkillCdState/createSkillCdIcon/removeSkillCdIcon + updateBottomIcons 收集 + clsUI 转发(:2943) |

## 关键决策

### 1. 协议时序坑 → "字段即缓存" A1 范式（对齐 onSyncForceHide）
- **根因**：`_troopUserNameUI` 在 `doAsyncTask()` 里才创建（showName 在其中），但 entity 在 `__init__` 就注册进 allForce（`EBASE.getEntity` 立即可用）。`doAsyncTask` 经 `CS.clsAsyncTask.addTask` 异步隔帧回调（base.lua:67）。回主城再出来 entity 全新重建，服务端进场景全量推 c_sync_force_show_cd_info 落在"已注册、doAsyncTask 未执行"窗口 → entity 在、`_troopUserNameUI` 为 nil。
- **选了 A1**（与 onSyncForceHide:5160 现有范式完全一致）：协议入口无脑存 `entity._skillCdInfos` 字段 + 调 apply；apply 内 `if self._troopUserNameUI then` 守卫（UI 没建跳过，但字段已存不丢）；doAsyncTask 里 showName 之后再 apply 一次。
- **没选 A0**（单独 _pending 队列，多余数据结构）；**没选 B**（cd 数据并进进场景全量 oci，架构最干净但要服务端改全量包结构）。A1→B 平滑：apply 函数和字段 B 可直接复用。
- **三要素**：①协议入口存业务字段 ②apply 带 UI 守卫 ③UI 创建时(doAsyncTask)从字段重新 apply。**字段是数据源，UI 只是视图。**

### 2. CD 值不写死，按 imlType 查 Skill 配置
- `getSkillCdByIml(skillType, effField, imlType)`：effField 区分 norEff→`getNorEff` / actEff→`getSkillActEff`；先遍历 eff 找 `e.imlType==imlType` 的 cd，找不到再用 `getSkillInfoByType().imlType` 平行数组按索引 i 取 `eff[i].cd`。兼容 `e.cd` 和 `e.parmTbl.cd`。
- imlType 与 norEff/actEff 是平行数组：`imlType={3173,3005}` 对应 `norEff[1]/[2]`。许褚 3173→`norEff[1].cd`=120。

### 3. CD 值懒加载缓存到 conf._cd（Lua 表引用语义）
- **坑**：不能在 `SKILL_CD_ICON_CONF` 表构造时写 `cd=getSkillCdByIml(...)`——①前向引用（函数定义在下，此时是全局 nil → require 直接崩）②表构造器内不能引用兄弟字段（effField/imlType 是 nil）③require 时机 DATA_SKILL 可能没就绪。
- **解法**：`getSkillCd(skillType,conf)` 懒加载：`conf._cd==nil` 才算并存 `conf._cd`，之后直接返回。conf 是 `SKILL_CD_ICON_CONF[skillType]` 的**引用**（非副本，Lua 表是引用类型），全地图所有同英雄部队共享同一张表，`_cd` 算一次全局复用。

### 4. timer 用 getTimerHander 不用全局 LUA_TIMER
- `self:getTimerHander():createFreNowTimer / :removeTimer`（hud 基类 handler）。hud release 时 handler 统一清理该 hud 上所有 timer，icon 对象靠 `_temp:Dispose()` 兜底销毁——所以不需要单独的 releaseSkillCdIcons（已删除）。参照文件内既有 `_reBirthTimer`/`_hitedEffTimer` 同款写法。

## 可复用模式

### 协议驱动的头顶 UI 状态（通用 = A1）
任何"服务端协议→头顶 UI 显示"且 UI 可能在协议到达前未创建的，都套这个模式（hideTag/perSkill/skillCd 同源）：
```lua
-- ① 协议入口(force.lua)
local function onSyncXxx(eid, data)
    local entity = EBASE.getEntity(eid)
    if entity then
        entity._xxxData = data          -- 无脑存字段
        entity:applyXxx()                -- apply（内部守卫）
    end
end
-- ② apply（entity 上，UI 守卫）
function clsForce:applyXxx()
    if not self._troopUserNameUI then return end
    if not self._xxxData then return end
    -- 用 self._xxxData 刷 UI
end
-- ③ doAsyncTask 里 showName 之后补刷
self:applyXxx()
```

### HUD 图标三态机
```lua
local now = SERVER_TIME.getCurrServerTime()
local state = active and 1 or (cdEndTime > 0 and cdEndTime - now > 0 and 2 or 0)
-- 0 → removeSkillCdIcon（隐藏）
-- 1 → setGrey(false) + mask:setVisible(false)（生效彩色）
-- 2 → setGrey(true) + mask:setVisible(true) + timer 扫光（冷却）
```

### 底部图标布局收集（updateBottomIcons）
list 收集：免战(`_warFreeHud`，用 setXY 定位) + `_bottomIcons` + `_skillCdIcons`(带 mask，用 .x/.y)。按 order 排序，每行 `maxPerRow=4` 超出换行，每行独立水平居中。skillCd 的 mask 跟随 base 同坐标。

## 注意事项
- **imlType 参数双重身份**：`updateSkillCdState(skillType, imlType, ...)` 入参 imlType 用于校验（`if imlType ~= conf.imlType then return`，只处理 conf 登记的 imlType）；getSkillCd 内部用 conf.imlType 查表（等价，因已校验）。
- **mask 定位用 .x/.y**：HProgressBar 也是 HWidget，和 HImage 一样用 `.x/.y` 字段；只有 `_warFreeHud`（lua 包装对象 clsWarFreeHud）才用 `setXY`。混用导致重叠（详见 [[hudgui_2026-07-30_bottom_icon_layout]]）。
- **effField=actEff 走 getSkillActEff**：郭嘉用 actEff（API 在 autocode/Skill.lua:43946），许褚/典韦用 norEff。
- **clsUI:updateSkillCdState 无条件转发 troop + fight**：两者互斥只显示一个，隐藏的也建 icon + 启 timer（状态同步），保证互斥切换时状态就绪。略有浪费但符合"两个 hud 都要持有状态"的设计。
- **美术资源待确认**：当前 icon=2430.png/2026.png/61025.png，mask=skill_iconbg.png。
- **s9 未同步**：s9 的 updateSkillCdState 链路仍是旧版（无 imlType、total 写死），s8 验证后需同步整套（A1 + 配置 + getSkillCd + getTimerHander）。

- **★norEff 与 actEff 的 cd 位置不同（getSkillCdByIml 兼容两种的根因）**：norEff(许褚/典韦)元素 cd 在顶层 `e.cd` 且元素**无** imlType（靠顶层 `imlType[i]` 平行下标）；actEff(郭嘉)元素 cd 在 `e.parmTbl.cd` 且元素**自带** `e.imlType`。坑：actEff 结尾 `},cd=90}}` 两层闭合括号易看漏、误判 cd 在顶层 → `e.cd` 取 nil → 郭嘉 total 落到 fallback 120（应 90）。所以读表必须 `e.cd or e.parmTbl.cd`，norEff 走回退分支 `eff[i].cd`(顶层)。

## 关联文件
| 角色 | 路径 |
|------|------|
| 协议定义 | s8/common/protocol/force/c_sync_force_show_cd_info.pto |
| 协议入口 + apply | s8/module/scene/entity/force.lua (onSyncForceShowCdInfo:5692 / updateSkillCdInfos:5703 / doAsyncTask:626 / 注册:5954) |
| 配置 + 图标实现 | s8/module/sceneUI/entityInfoIcon.lua (SKILL_CD_ICON_CONF:355 / getSkillCdByIml:379 / getSkillCd:406 / troop:552,592,609 / fight:2765,2806,2823 / clsUI:2935,2943) |
| 范式参照 | onSyncForceHide:5160 + onSyncHideTag:760（草丛隐身，A1 同款） |
| entity 生命周期 | s8/module/scene/entity/base.lua:67 createAsynTask / baseForce.lua:33 注册 allForce |
| HUD 基类 | s8/module/sceneUI/hudBase.lua (getTimerHander / release→_temp:Dispose) |
| Skill 配置 | autocode/Skill.lua (getNorEff/getSkillActEff/getSkillInfoByType) |
