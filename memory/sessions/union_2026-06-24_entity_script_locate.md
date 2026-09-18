---
project: union
date: 2026-06-24
seasons: s7~s9
description: 从 UI 面板追踪墨守楼实体脚本，总结场景实体定位方法论
related_projects:
  - project_union
---

# 联盟器械 - 墨守楼实体脚本定位 (s7~s9)

## 本次任务

查找 UnionEquipment 面板中 type=6（墨守楼/光环塔）对应的场景实体脚本，预备添加点击音效。

## 改动文件

无代码改动（本次为查找定位，音效 ID 预留暂未实施）。

## 调用链：UnionEquipment 面板 → 场景实体

```
UnionEquipment.lua (BTN_LIST_CTRL type=6, 被跳过)
  → btnName_2_etype 只有 5 个: TANK(57)→CROSS_BOW(55)→TRAP(56)→FENCE(153)→HUGE_BOW(177)
  → type=6 无对应 ETYPE，是墨守楼特殊类型
    → resIcon.lua: resType=7=墨守楼
    → const.lua: ETYPE_AURA_TOWER = 196 (光环塔)
      → haloTower.lua (场景实体脚本)
```

## 联盟器械 ETYPE → 实体脚本对照表

| 中文名 | ETYPE 常量 | 值 | 实体脚本 |
|--------|-----------|-----|----------|
| 投石车/吕公车 | `ETYPE_TANK` | 57 | `tank.lua` |
| 弩台/防守强弩 | `ETYPE_CROSS_BOW` | 55 | `crossbow.lua` |
| 陷阱 | `ETYPE_TRAP` | 56 | `trap.lua` |
| 拒马 | `ETYPE_FENCE` | 153 | `fence.lua` |
| 床弩 | `ETYPE_HUGE_BOW` | 177 | `hugebow.lua` |
| 墨守楼/光环塔 | `ETYPE_AURA_TOWER` | 196 | `haloTower.lua` |

> 所有实体脚本位于 `s*/module/scene/entity/`。墨守楼仅 s7~s9 存在。

## 实体定位方法论

### 输入信息 → 定位路径

| 你有什么 | 搜什么 | 精度 |
|----------|--------|------|
| 中文名（如"墨守楼"） | `Language/CN/` 搜中文 → `resIcon.lua` 查 resType → entity 目录搜 `resType` 值 | ★★★ |
| ETYPE 数值（如 196） | `const.lua` 搜 `= 196` 找常量名 → entity 目录搜常量名 | ★★★ |
| 协议函数名 | 搜 `for_maker.c_flush_` → 每个实体文件底部有绑定 | ★★☆ |
| 日志中的 entityId | ❌ 服务端随机 ID，不可搜 | ☆☆☆ |
| 日志中的 grid type | ❌ 地形格类型，非实体类型 | ☆☆☆ |

### 运行时日志的坑

`s9/module/scene/base.lua:2303` 打印 `"is entity"` 日志时只输出 `entityId` 和 `grid type`，**没有输出 `entity:getEntityType()`**。以后要定位实体类型，需要临时加一行 `'eType: ', entity:getEntityType()`。

### 实体创建协议模式

每个场景实体文件底部通过 `for_maker.c_flush_xxx` 绑定服务端推送：

```lua
-- haloTower.lua 底部
function __init__()
    for_maker.c_flush_auratower = onFlushHaloTower  -- 服务端推送创建实体
    for_maker.c_up_auratower_time = onSyncFinishTime  -- 同步建造进度
end
```

搜 `for_maker.c_flush_` 可一次获取全部实体创建入口。

### 路径速记

```
s9/module/scene/entity/haloTower.lua    -- 墨守楼实体（点击/建造/销毁/HUD图标）
s9/panel/union/CityHaloTowerInfo.lua    -- 点击后左侧信息面板
s9/panel/union/UnionPlaceHaloTower.lua  -- 布设面板
s9/module/scene/entity/preBuild/preUnionEquip.lua  -- 布设预览基类（共用）
s7/module/sceneUI/resIcon.lua           -- 大地图 HUD 图标映射 (TYPE_TO_IMG)
```

## 关键决策

### 音效添加位置
- **选了**: 在 `haloTower.lua` 的 `onClick()` 函数开头加 `WWISE_MANAGER.getInstance():playEffectById(id)`
- **原因**: 其他器械实体（hugebow/tank/crossbow）的 onClick 目前也没有点击音效，保持统一入口
- **参考**: 同文件已有音效模式：建造中 10364、建造完成 10365、销毁 3095

## 注意事项

- 墨守楼在 s1~s6 不存在，只有 s7/s8/s9 有 haloTower.lua
- `base.lua:2294` 已有 `ENT_CLICK_SOUND` 表（目前为空），如果要做通用点击音效应优先用这个表，而非在各自 onClick 里加
- `resIcon.lua` 位于 `s*/module/sceneUI/`，不在 `scene/entity/` 下
- 面板代码在 s1 的 UnionEquipment.lua，实体代码在 s7~s9，说明面板逻辑多赛季共用但实体按赛季扩展

## 关联文件

| 角色 | 路径 |
|------|------|
| 面板入口 | `s1/panel/union/UnionEquipment.lua` |
| 场景实体 | `s9/module/scene/entity/haloTower.lua` |
| HUD 图标 | `s7/module/sceneUI/resIcon.lua` |
| 点击分发 | `s9/module/scene/base.lua` |
| ETYPE 定义 | `s1/common/const.lua` |

## 后续工作

- [ ] 在 haloTower.lua 的 onClick 中添加墨守楼点击音效（音效 ID 待定）
