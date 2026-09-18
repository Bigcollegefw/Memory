---
project: cityGate
date: 2026-06-24
seasons: s1~s1001 通用
description: 城池关隘解锁时间用群组ID动态拼接key替代checkNewServer二选一，支持按地区配置不同解锁时间
related_projects: []
---

# 城池关隘解锁时间 - 群组ID动态拼key替代新旧服二选一

## 本次任务
策划希望在城池/关隘解锁时间配置中新增按地区（服务器群组）区分的分表，代码层面用 `getSrvGroupId()` 动态拼接字段名替代原来 `checkNewServer()` 的硬编码二选一。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | `autocode/City/s1/NPCCity.lua` | `getUnlockDay()` 改为读 `UnlockSrvTime` 分表 + `getSrvGroupId()` 拼key |
| 修改 | `autocode/Gate/s1/Gate.lua` | `getUnlockSrvTime()` 同上改为读分表拼key |
| 参考 | `base/module/funclib.lua:1541-1548` | `getServerGroupId()` 获取群组ID的接口 |
| 参考 | `base/module/funclib.lua:2490-2499` | `getCityUnlockTime()` / `getGateUnlockTime()` 解锁时间计算 |
| 参考 | `s1/panel/unionInst/UnionCityDataMgr.lua:243-265` | `canDeclare()` 宣战判断入口 |

## 关键决策

### 从 checkNewServer 二选一到群组ID多档
- **旧逻辑**: 每个城池/关隘存两个字段 `UnlockSrvTime`(旧服) 和 `UnlockSrvTimeNew`(新服)，靠 `checkNewServer()`（serverId > 4185）二选一
- **新逻辑**: 建 `UnlockSrvTime` 子表，用 `getSrvGroupId()` 动态拼 key `"UnlockSrvTime{groupId}"`，策划在 Excel 里按群组加列即可
- **原因**: 旧方案只支持两档，新方案支持 N 个地区，且群组ID天然对应地区，新增地区只需加列不写代码

### 最终实现代码
```lua
local function getSrvGroupId()
    if globalTagTbl and globalTagTbl.isClientG then
        return FUNCLIB.getServerGroupId()
    end
    return GAME.SRV_GROUP_ID
end

-- 城池
function getUnlockDay(cityType)
    local tbl = GetContent("UnlockSrvTime")
    local info = tbl[cityType]
    local groupId = getSrvGroupId()
    local key = string.format("UnlockSrvTime%s", groupId)
    return info[key]
end

-- 关隘
function getUnlockSrvTime(gateType)
    local tbl = GetContent("UnlockSrvTime")
    local info = tbl[gateType]
    local groupId = getSrvGroupId()
    local key = string.format("UnlockSrvTime%s", groupId)
    return info[key]
end
```

### 群组ID的作用
- `FUNCLIB.getServerGroupId()` 返回整型群组ID（如4/5/6/99），默认值99
- 群组ID = 地区标识，同一地区所有服务器共享同一个群组ID
- `Season.lua` 的 `Const` 中已有群组ID用法（如联盟人数上限按群组区分 `[99]`/`[4]`/`[5]`...）

## 可复用模式
- `globalTagTbl.isClientG` 判断客户端环境，区分 `FUNCLIB.getServerGroupId()` 和 `GAME.SRV_GROUP_ID`
- `string.format("UnlockSrvTime%s", groupId)` 动态拼配置key
- 服务端校验链: 配置源表(Excel) → autocode导出 → 服务端逻辑(json校验) → 客户端(funclib参数校验)，需同步修改

## 注意事项
- **autocode 文件是自动生成的**（`--autogen-begin`），手动改会被下次导表覆盖，必须从服务端配置源表（Excel）改起
- **服务端必须同步改**：客户端 `canDeclare` 只是 UI 预判断（灰按钮），真正的宣战权限校验在服务端
- 关隘 `Gate.lua` 已有 `UnlockSrvTime.Content` 分表（按国家 CN/KR/TH/TW/VI），是新方案的参考模板
- 城池 `NPCCity.lua` 解锁时间是整数（天），关隘 `Gate.lua` 解锁时间是 `{day, hour}` 数组

## 完整调用链

### 城池解锁时间
```
UnionCityDataMgr:canDeclare(cityType)
  → FUNCLIB.getCityUnlockTime(cityType)           [funclib.lua:2490]
    → DATA_NPCCITY.getUnlockDay(cityType)         [NPCCity.lua:11738]
      → GetContent("UnlockSrvTime")[cityType]     [新分表]
        → key = "UnlockSrvTime" .. getSrvGroupId()
    → FUNCLIB.getUnlockTime(day, const_3064_hour) [funclib.lua:2482]
```

### 关隘解锁时间
```
UnionCityDataMgr:canDeclare(gateType)
  → FUNCLIB.getGateUnlockTime(gateType)           [funclib.lua:2495]
    → DATA_NPCGATE.getUnlockSrvTime(gateType)     [Gate.lua:2024]
      → GetContent("UnlockSrvTime")[gateType]     [新分表]
        → key = "UnlockSrvTime" .. getSrvGroupId()
    → FUNCLIB.getUnlockTime(day, hour)            [funclib.lua:2482]
```

## 关联文件
| 角色 | 路径 |
|------|------|
| 城池配置表 | `autocode/City/s{season}/NPCCity.lua` |
| 关隘配置表 | `autocode/Gate/s{season}/Gate.lua` |
| 核心计算 | `base/module/funclib.lua` |
| 宣战判断 | `s{season}/panel/unionInst/UnionCityDataMgr.lua` |
| 赛季阶段 | `autocode/Season/s{season}/Season.lua` |
| 魔数定义 | `s{season}/common/module/magic_num.lua` (SCONFIG_BEGINID=4185) |

## 后续工作
- [ ] 服务端配置源表（Excel）新增 `UnlockSrvTime` 分表 Sheet
- [ ] 服务端宣战校验逻辑适配新分表
- [ ] 各赛季重新导表生成 autocode
- [ ] 客户端确认 `canDeclare` 不需要额外改动（funclib 层已适配）
