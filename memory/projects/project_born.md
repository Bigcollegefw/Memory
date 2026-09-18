---
project: born
seasons: s1~s9, s1001 通用
description: 选州/出生州系统 — Born 数据表、ChoosePlace 面板、area_birth_status 拥挤度协议缓存
---

# Born 选州/出生州 (s1~s9, s1001 通用)

## 核心文件

| 角色 | 路径 | 说明 |
|------|------|------|
| 数据表 | `autocode/Born.lua` | 所有赛季州郡配置，自动生成 |
| 初始选州 Panel | `s*/panel/choosePlace/ChoosePlace.lua` | View 壳子，通用 |
| 初始选州 Logic | `s*/panel/choosePlace/birth.lua` | TYPE.BIRTH 业务逻辑 |
| 再起选州 Logic | `s*/panel/policy/rebirth.lua` | TYPE.REBIRTH 业务逻辑 |
| 备战选州 Panel | `base/panel/season/SeasonBudgetBornS*.lua` | 跨赛季共用 |
| 缓存 MGR | `s*/module/userDataMgr.lua` | 缓存 `_areaBirthStatus` |
| FGUI 层级 | `.claude/fgui_hierarchy/Born.md` | Born/Born1001/ComBorn/Borns2~7 等组件 |
| FGUI 层级 | `.claude/fgui_hierarchy/Common.md` | ComStateMem 组件定义 |

## 两套选洲流程

### 流程 A: 初始选州 (CHOOSE_PLACE, TYPE.BIRTH)
- 入口: `enterGame/base.lua:586` 当 `globalArgs.birthTag` 时创建
- Panel: `s*/panel/choosePlace/ChoosePlace.lua` → `Born` 包 / `Born`/`Borns2~7` 组件
- Logic: `s*/panel/choosePlace/birth.lua` (CHOOSE_PLACE_BIRTH)
- 协议: `s_req_birth_info` → `c_req_birth_info` / `s_select_area_birth` → `c_select_area_birth`

### 流程 B: 备战选州 (SEASON_BUDGET_BORN_S{season})
- 入口: `SeasonPublic.lua` 点击 btnBorn 按钮
- Panel: `base/panel/season/SeasonBudgetBornS*.lua` → `Born` 包 / `NewBudgetBorn_S*` 组件
- 协议: `s_sst_select_area_info` → `c_sst_select_area_info` / `s_sst_select_birth` → `c_sst_select_birth`

## Panel/Logic 分离模式

ChoosePlace 是壳子，根据 `showType` 动态绑定 logic:
```
ChoosePlace:InitFunc(showType)
  → switchLogicObj(showType, self)    -- self = panel 引用
    → LOGIC_CONF[showType]:New(panel)
      → logic:init(...)                -- logic 通过 self:getPanel() 操作 UI
```

| showType | Logic 类 | 文件 |
|----------|---------|------|
| TYPE.BIRTH (1) | CHOOSE_PLACE_BIRTH | birth.lua |
| TYPE.REBIRTH (2) | CHOOSE_PLACE_REBIRTH | rebirth.lua |

## Born.lua 数据结构

关键函数（1493 行起）:
- `getSeasonSheetName()` → 返回 `"Borns" .. season`
- `getStateInfo(state)` → `{Born, Name, Position, LinkState, State, SideIdx, ...}`
- `isBirthArea(areaIdx)` → 判断 `Born == 1`
- `getStateByAreaIdx(areaIdx)` → `State` 字段 (1=一级州, 2=二级, 3=三级)
- `getBornLimitBySeason(season)` → 该赛季每州容量上限

赛季 1001（新手赛季）使用 `Borns1001`，与 S1 的 `Borns1` 内容相同。

## ComStateMem 组件

`Common` 包中定义: `ctrl: color[绿色(0),橙色(1),红色(2)] scale[大,小]`
- 子节点: `iconRen1~6` (6 个 Image) + `click` (Graph)
- **Graph 节点默认 touchEnabled=false**，必须手动 `setTouchEnabled(true)`
- 用法: `comStateMem:setControllerIndex("color", status - 1)` (协议 status 1/2/3 → 控制器 0/1/2)

## area_birth_status 协议缓存模式

```lua
-- USER_DATA_MGR.__init__ 中注册监听（全局单例，始终在线）
self:registerNetEvent("c_req_area_birth_status", function(self, areaBirthStatus)
    self._areaBirthStatus = {}
    for _, info in ipairs(areaBirthStatus) do
        self._areaBirthStatus[info.areaIdx] = info.status
    end
end)

-- 对外暴露 getter
function clsMgr:getAreaBirthStatus(areaId)
    return self._areaBirthStatus and self._areaBirthStatus[areaId]
end
```

发送方（各消费面板自行发起）: birth.lua / UnionJoin / Act1026
消费方: 从 `USER_DATA_MGR.getInst():getAreaBirthStatus(areaIdx)` 读取

## 相关会话
- [born_2026-07-07_area_birth_status_cache.md](born_2026-07-07_area_birth_status_cache.md) — area_birth_status 协议缓存收归 USER_DATA_MGR + ChoosePlace/Act1026 comStateMem 渲染
