# 城池关隘解锁 (s1~s1001 通用)

## 核心文件
| 角色 | 路径 |
|------|------|
| 城池配置（autocode） | `autocode/City/s{season}/NPCCity.lua` |
| 关隘配置（autocode） | `autocode/Gate/s{season}/Gate.lua` |
| 解锁时间计算（base层） | `base/module/funclib.lua` |
| 宣战判断入口 | `s{season}/panel/unionInst/UnionCityDataMgr.lua` |
| 赛季阶段配置 | `autocode/Season/s{season}/Season.lua` |

## 关键函数
| 函数 | 位置 | 说明 |
|------|------|------|
| `FUNCLIB.getCityUnlockTime(cityType)` | funclib.lua:2490 | 城池解锁时间戳 |
| `FUNCLIB.getGateUnlockTime(gateType)` | funclib.lua:2495 | 关隘解锁时间戳 |
| `FUNCLIB.getUnlockTime(day, hour)` | funclib.lua:2482 | 开服时间 + 天数偏移 → UTC 零点 |
| `FUNCLIB.getServerGroupId()` | funclib.lua:1541 | 获取群组ID（默认99） |
| `FUNCLIB.isInCityWarTime()` | funclib.lua:2475 | 每日攻城战时段判断（Const key 3066） |
| `DATA_NPCCITY.getUnlockDay(cityType)` | NPCCity.lua | 城池解锁天数 |
| `DATA_NPCGATE.getUnlockSrvTime(gateType)` | Gate.lua | 关隘解锁 {day, hour} |
| `UnionCityDataMgr:canDeclare(type, dir, args)` | UnionCityDataMgr.lua:243 | 宣战可行性综合判断 |

## 配置结构

### 城池解锁时间
```lua
-- 旧: City.Content 内嵌字段
UnlockSrvTime    = 4,    -- 旧服解锁天数
UnlockSrvTimeNew = 4,    -- 新服解锁天数

-- 新: UnlockSrvTime 子表
UnlockSrvTime.Content = {
    [1001] = { UnlockSrvTime4 = 4, UnlockSrvTime5 = 4, UnlockSrvTime99 = 4 },
    ...
}
```

### 关隘解锁时间
```lua
-- 旧: Gate.Content 内嵌字段
UnlockSrvTime    = {6, 11},    -- {day, hour}
UnlockSrvTimeNew = {6, 11},

-- 已有: UnlockSrvTime 子表（按国家 CN/KR/TH/TW/VI）
-- 新: 改为按群组ID
UnlockSrvTime.Content = {
    [101] = { UnlockSrvTime4 = {6,11}, UnlockSrvTime5 = {5,11}, ... },
    ...
}
```

## 群组ID
- 接口: `FUNCLIB.getServerGroupId()`，客户端通过 `loginObj:getServerGroupId()` 获取，默认值 99
- 群组ID = 地区标识，同一地区所有服务器共享
- 配置 key 格式: `"UnlockSrvTime" .. groupId`，如 `UnlockSrvTime4`、`UnlockSrvTime99`

## 架构注意
- **autocode 是自动生成文件**（`--autogen-begin`），改配置必须从服务端 Excel 源表改起然后重新导表
- **服务端必须同步**：客户端 `canDeclare` 只是 UI 预判断，真正校验在服务端
- 城池解锁只存天数（整数），小时统一从 `Const key 3064` 读取
- 关隘解锁存 `{day, hour}` 完整信息

## 相关会话
- [.claude/memory/sessions/cityGate_2026-06-24_unlock_time_sub_table.md](.claude/memory/sessions/cityGate_2026-06-24_unlock_time_sub_table.md) — 群组ID动态拼key替代新旧服二选一
