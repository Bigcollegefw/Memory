---
name: project_union
description: 联盟面板项目经验 (s1~s9)
type: project
---

# 联盟面板 (s1~s9 通用)

## 关键文件/路径

### 联盟成员管理 (unionMember)
- `s*/panel/unionMember/UnionMember.lua` — 联盟成员列表主面板（虚拟列表 + 搜索 + 排序）
- `s*/panel/unionMember/UnionCreateGroup.lua` — 创建/编辑联盟分组
- `s*/panel/unionMember/UnionGroupDetail.lua` — 分组详情
- `s*/panel/unionMember/UnionApply.lua` — 入盟申请
- `s*/panel/unionMember/UnionOfficial.lua` — 官职管理
- `s*/panel/unionMember/UnionMemData.lua` — 成员数据详情
- `s*/panel/unionMember/UnionCommission.lua` — 委托
- `s*/panel/unionMember/ImpeachVote.lua` — 弹劾投票
- `s*/panel/unionMember/ImpeachInitiate.lua` — 发起弹劾
- `s*/panel/unionMember/UnionDailyContriDetail.lua` — 每日贡献详情
- `s*/panel/unionMember/unionGroupMgr.lua` — 分组管理 DataMgr

### 联盟核心
- `s*/panel/union/unionDataMgr.lua` — 联盟主数据管理器（含补给点数据 `isSupplyFlag`/`_supplyFlagInfo`/`_strategySupplyEntity`，计策效果 `_strategyList`；补给链路见 [project_supply_point](project_supply_point.md)）
- `s*/panel/union/unionAuthDataMgr.lua` — 权限数据
- `s*/panel/union/UnionCreate.lua` — 创建联盟
- `s*/panel/union/UnionJoin.lua` — 加入联盟
- `s*/panel/union/UnionSetting.lua` — 联盟设置

### 其他子模块
- `s*/panel/unionBattle/` — 联盟战斗
- `s*/panel/unionCard/` — 联盟卡片
- `s*/panel/unionBox/` — 联盟宝箱
- `s*/panel/unionPub/` — 联盟酒馆
- `s*/panel/unionTech/` — 联盟科技
- `s*/panel/unionInst/` — 联盟建筑
- `s*/panel/unionFightTeam/` — 联盟战队
- `s*/panel/unionMission/` — 联盟任务

## 技术栈
- 语言: Lua
- UI框架: FGUI (FairyGUI)
- 虚拟列表: `virtualize() + setItemsNum() + itemRenderer` 模式

## 虚拟列表模式

```lua
-- 注册虚拟列表
list:virtualize(self, {
    itemRenderer = renderFunc,       -- 渲染回调
    defaultUrl = PACKAGE.getItemUrl("Union", "ComMember"),
})
list:setItemsNum(table.size(self._dataList))  -- 只传数量

-- 渲染回调签名：self, idx, item（idx 从 0 开始）
local function renderFunc(self, idx, item)
    local data = self._dataList[idx + 1]  -- 用 idx 从数据源取数据
end
```

- `setItemsNum` 只传数量，数据源维护在 `self` 的列表中
- 刷新: 修改数据源 → `setItemsNum(n)` → `refreshVirtualList()`
- 搜索: 替换数据源为过滤结果 → 重建列表

## 搜索+排序联动模板

```lua
function sortList()
    -- 区分搜索态：操作过滤后的列表还是全量列表
    local list = hasSearchText() and self._displayList or self._fullList
    table.sort(list, comparator)
    if hasSearchText() then
        self._displayList = list
    else
        self._fullList = list
    end
end
```

## 多数据列表同步原则（如 UnionCreateGroup）

- 完整列表 + 搜索过滤视图两套数据时
- **核心规则**: 修改完整列表后必须重建搜索视图
- **操作过滤列表中的元素**: 用 userId 在完整列表中查找下标，不能用 display index


## 联盟器械实体脚本 (s7~s9)

### ETYPE → 实体脚本对照

| 中文名 | ETYPE 常量 | 值 | 实体脚本 (s*/module/scene/entity/) |
|--------|-----------|-----|------|
| 投石车 | `ETYPE_TANK` | 57 | `tank.lua` |
| 弩台 | `ETYPE_CROSS_BOW` | 55 | `crossbow.lua` |
| 陷阱 | `ETYPE_TRAP` | 56 | `trap.lua` |
| 拒马 | `ETYPE_FENCE` | 153 | `fence.lua` |
| 床弩 | `ETYPE_HUGE_BOW` | 177 | `hugebow.lua` |
| 墨守楼 | `ETYPE_AURA_TOWER` | 196 | `haloTower.lua` |

### 定位实体脚本的方法

1. **搜中文名** → `resIcon.lua` 查 resType → entity 目录搜 resType 值
2. **搜 ETYPE** → `const.lua` 找常量名 → entity 目录搜常量名
3. **搜协议** → `for_maker.c_flush_` 可获取全部实体创建入口

### 关键文件路径

- 器械面板: `s1/panel/union/UnionEquipment.lua` (s1~s1001 共用)
- HUD 图标: `s*/module/sceneUI/resIcon.lua`
- 实体目录: `s*/module/scene/entity/`
- 布设预览基类: `s*/module/scene/entity/preBuild/preUnionEquip.lua`
- 点击分发: `s*/module/scene/base.lua`

## 跨州加盟 Act1026

### 核心文件
- `s*/panel/activity/Act1026.lua` — 跨州加盟活动面板
- `s*/module/act1026Mgr.lua` — 活动数据管理
- `s*/panel/activity/ActLib.lua` — 活动库 (isAct1026Open, tryCreateAct1026Mgr)
- `s*/panel/union/UnionJoin.lua` — 加盟入口（监听 onAct1026DataChange）
- `s*/panel/union/UnionInvited.lua` — 邀请面板（监听 onAct1026DataChange）

### FGUI 组件层级 (Act1026 包)
- `ComState_1` ~ `ComState_7`: FGUI 模板（每赛季州UI布局），Lua **不直接引用**
- `ComMap` 中的 `comState_{season}_{idx}`: 模板实例（小写 c），Lua 通过 `getComStateName()` 动态拼接访问
- 查询 FGUI 组件引用时注意**模板 vs 实例**的命名差异

## 相关会话

- [union_2026-06-20_virtual_list_search_sort.md](../sessions/union_2026-06-20_virtual_list_search_sort.md) — 虚拟列表搜索排序联动 + CreateGroup 数据结构修复
- [union_2026-06-24_entity_script_locate.md](../sessions/union_2026-06-24_entity_script_locate.md) — 墨守楼实体脚本定位 + 场景实体查找方法论
- [union_2026-07-07_act1026_comstate_hierarchy.md](../sessions/union_2026-07-07_act1026_comstate_hierarchy.md) — Act1026 ComState_1~7 FGUI模板与Lua实例引用层级关系
