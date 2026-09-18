---
project: dressup
date: 2026-08-12
seasons: 本次改动 s6；DressUp 勋章系统 s2~s9 结构通用
description: 勋章tab新增巅峰服勋章(22003)显示 + 修复跳转路径两个bug + level越界保护
related_projects:
  - project_item
---

# 装扮勋章系统 (s6 改动, s2~s9 通用) - 新增巅峰服勋章 22003 + 跳转bug修复

## 本次任务
在 DressUp 勋章 tab 增加"巅峰服勋章"(adornId 22003，由物品 17279 的 DressId 关联)的显示，行为仿荣绶(22001，officialLv 驱动等级)；修复从物品详情跳转到该勋章的两个 bug；加 level 越界保护。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | s6/panel/DressUp.lua `tryInitJumpInfo` L258-261 | 加 OFFICIAL_MEDAL 跳转分支：`_curTab=TOP_CNT` + `_wdSubTab=OFFICIAL_MEDAL` + `_adornSelected=jumpAdornId` |
| 改 | s6/panel/DressUp.lua `updateAdornContentPanel` L719-734 | 控制器显隐加 Champion（offMedal/FengHua/Champion 三选一，selected=22003→Champion=1）|
| 新增 | s6/panel/DressUp.lua `updateAdornContentPanel` L772-802 | 22003 渲染分支（仿荣绶，配置读 Act1093.ChampionMedal）|
| 改 | s6/panel/DressUp.lua `initPanel` L3391 | `_wdSubTab = _wdSubTab or WDCtrlTab[1].tab`（防跳转预设被默认值覆盖）|
| 改 | s6/panel/DressUp.lua `initPanel` L3401-3410 | Tab 控制器按 `_wdSubTab` 选 WDCtrlTab 的 ctrl（原来用父tab ctrl 导致显示问鼎topcnt）|
| 改 | s6/panel/DressUp.lua L782 | `level = math.min(officialLv or 0, #listData)` 防 officialLv 越界 |

> FGUI 侧（非 Lua 改动，美术在 Costume 包配）：`comChampionMedal`列表容器(gear=Disp:Champion)、`ButtonTabChampionMedal`列表item、`ComMedal`组件 kind 加"巅峰服勋章"状态(index=1) + ChampionMedal控制器[1阶,2阶,3阶] + iconChampion Loader。

## 关键决策

### 22003 复用荣绶模式（officialLv 驱动）
- **选了**: 仿荣绶(22001)，等级用 `DRESSUP_LIB.getAdornOfficialLv(22003)`，配置读 `DATA_ACTIVITY_1093.GetContent("ChampionMedal")`（3阶，仅 DressName 字段）
- **原因**: 服务端确认和荣绶一样用 officialLv；荣绶渲染模板成熟可复用
- **没选**: 仿风华(12002)的积分制——风华是 score→rank，22003 是经验升阶，机制不同

### 跳转 bug 1：_wdSubTab 被 initPanel 覆盖
- **现象**: 跳转后显示问鼎 topcnt
- **根因**: tryInitJumpInfo 设了 `_wdSubTab=OFFICIAL_MEDAL`，但 initPanel 的 fireAndCallFunc 回调里 `self._wdSubTab = subConf.WDCtrlTab[1].tab` 重置成默认(TOP_CNT)
- **修复**: L3391 改 `_wdSubTab = self._wdSubTab or ...`，保留跳转预设

### 跳转 bug 2：Tab 控制器设成父tab的ctrl（真根因）
- **现象**: bug1 修了（print 确认 _wdSubTab=18 正确、updatePanel 走 Medal、22003分支执行 level=1），但视觉仍是 topcnt；手动点 xjTab"常规"才正常
- **定位**: 三层 print（updatePanel的upFunc选择 / updatePanel_Medal入口 / updateAdornContentPanel的totalShowCnt+分支）确认代码路径全对，问题在显示层
- **根因**: initPanel L3401 `setControllerIndex("Tab", subConf.ctrl)`，subConf=subs[TOP_CNT].ctrl=13（"问鼎次数"状态），导致 `comuplistWd`(问鼎列表, gear=Disp:Tab[问鼎次数])显示、盖住 `comChampionMedal`。应取 _wdSubTab 对应的 WDCtrlTab[2].ctrl=18（"常规勋章"）
- **修复**: L3401-3410 按 `_wdSubTab` 在 WDCtrlTab 里找对应 ctrl，找不到才用 subConf.ctrl

### level 越界保护
- **背景**: 服务端 officialLv 可能 >3（配置 ChampionMedal 只有3阶）
- **越界表现(level=4)**: selectLevel=4 无 item 匹配→Button 全0无选中；unlock 全1无"当前阶"高亮；ChampionMedal[3] 控制器越界
- **修复**: `level = math.min(officialLv or 0, #listData)`，≥3 都稳定显示最高阶

## 可复用模式

### 勋章/等级列表渲染模板（updateAdornContentPanel 内）
```lua
updateGainCntFunc = function(adornId, level)
    local comMedal = self:getWidgetChild("comMedal")
    comMedal:setControllerIndex("kind", <kindIndex>)        -- 荣绶0/巅峰服1/风华2
    comMedal:setControllerIndex("<MedalCtrl>", level-1)     -- OffMedal/ChampionMedal/FenghuaMedal
end
local listData = <DATA>.GetContent("<Sheet>")
local level = math.min(DRESSUP_LIB.getAdornOfficialLv(selected) or 0, #listData)  -- 必加clamp
local selectLevel = level == 0 and 1 or level
for randIdx, info in ipairs(listData) do
    item:setControllerIndex("Rank", randIdx-1)
    item:setControllerIndex("unlock", level==randIdx and 2 or (level>randIdx and 1 or 0))  -- 2当前/1已解锁/0未解锁
    item:setControllerIndex("Button", selectLevel==randIdx and 1 or 0)
end
```

### 跳转到二级tab（WDCtrlTab）的正确姿势
`tryInitJumpInfo` 设三件套：`_curTab=父tab(TOP_CNT)`、`_wdSubTab=二级tab(OFFICIAL_MEDAL)`、`_adornSelected=目标adorn`。**不能直接 `_curTab=二级tab`**——OFFICIAL_MEDAL(18) 在 NOT_TAB 里、不在 subs 顶层（它是 TOP_CNT 的 WDCtrlTab[2]），直接设会触发 `conf.subs[18]=nil` 报错。参照行军套装（L253-255）也是归到父tab。

### WDCtrlTab 的 Tab 控制器设置
initPanel 回调里设 Tab 控制器，**按 _wdSubTab 在 WDCtrlTab 里找 ctrl**，不要用父tab的 subConf.ctrl：
```lua
local tabCtrl = subConf.ctrl
if subConf.WDCtrlTab then
    for _, wdConf in pairs(subConf.WDCtrlTab) do
        if wdConf.tab == self._wdSubTab then tabCtrl = wdConf.ctrl; break end
    end
end
self:setControllerIndex("Tab", tabCtrl)
```

## 注意事项 / 踩坑
- **ComMedal kind 状态顺序** `[官职勋章(0), 巅峰服勋章(1), 风华(2)]`——巅峰服插在中间(index=1)不是末尾，setControllerIndex("kind",1)
- **Lua 全局变量坑**: 赋值漏 `local` 会变全局变量(_G.xxx)，**不报错**但残留污染下次调用。本次 tabCtrl 曾因注释掉 `local tabCtrl=subConf.ctrl` 而"巧合能跑"（跳转每次匹配到），但非WDCtrlTab分支会用残留值出错。99%的赋值都要加 local
- **officialLv 越界**: 服务端可能返回超阶值，等级列表/控制器索引都要 `math.min(x, #listData)` clamp
- **跳转bug定位法**: 静态推理不出时，三层 print 定位——①updatePanel 选完upFunc后打印upFunc是Medal还是topCnt ②updatePanel_Medal/topCnt入口 ③updateAdornContentPanel入口(分支+totalShowCnt)。本次靠这招区分了"代码路径对但显示层错"
- **跨赛季同步**: DressUp.lua 结构 s2~s9 一致，本次 s6 改动若其他赛季也要支持，按 `elseif selected == 12002` 分支定位（行号各赛季不同）

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | s6/panel/DressUp.lua |
| 装扮数据管理 | s6/module/dressUpDataMgr.lua（`_adornGotTbl`/`_adornUseTbl`, officialLv 来源, 协议注册）|
| 装扮库函数 | s6/panel/dressUpLibrary.lua（getAdornOfficialLv / getDressUpMedalPicNameByLv / getUsingAdornByAdornType）|
| 巅峰服配置 | autocode/ActReward/Act1093.lua（ChampionMedal sheet, 3阶; `DATA_ACTIVITY_1093.GetContent`）|
| 荣绶配置(参照) | autocode/OfficialMedal.lua（Level sheet 5阶; `DATA_OFFICIAL_MEDAL.getAllLevelInfo`）|
| 风华配置(参照) | autocode/DressUp/DressupRankReward.lua（Reward sheet 24档积分）|
| 装扮基础表 | autocode/DressUp/Costume.lua（22001/12002/22003 均 DressType=22, CanUpLevel=1）|
| FGUI 组件 | .claude/fgui_hierarchy/Costume.md（ComMedal / comChampionMedal / ButtonTabChampionMedal）|
| 物品→装扮映射 | autocode/Item.lua（17279 DressId=22003）|
