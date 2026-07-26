---
project: union
date: 2026-07-07
seasons: s1~s9 + s1001 通用
description: Act1026 跨州加盟 ComState_1~7 组件层级关系 — FGUI 模板 vs Lua 实例引用
related_projects:
  - project_union
---

# 联盟 (s1~s9) - Act1026 ComState_1~7 组件层级与引用关系

## 本次任务
查 Act1026 包中 `ComState_1` ~ `ComState_7` 组件在哪些 Lua 脚本中被使用。

## 核心发现

### ComState_1~7 是 FGUI 模板，Lua 不直接引用

**Lua 脚本中完全没有 `ComState_1` ~ `ComState_7` 的直接引用**。项目全目录搜索仅命中 `.claude/fgui_hierarchy/Act1026.md`。

原因：`ComState_1` ~ `ComState_7` 是 FGUI 编辑器内的**组件模板**（prefab），存储在 `Act1026_fui.bytes` 二进制文件中。Lua 层面使用它们在 `ComMap` 容器中的**实例**。

### 层级关系

```
Act1026 包 (Act1026_fui.bytes)
├── ComState_1  ← 模板: 1赛季州UI (State ctrl: 江东/荆南/巴蜀/西凉/河北/青徐/其他)
├── ComState_2  ← 模板: 2赛季州UI (State ctrl: 扬州/交州/巴蜀/凉州/幽州/青徐/其他)
├── ComState_3  ← 模板: 3赛季州UI
├── ComState_4  ← 模板: 4赛季州UI (郡级，如会稽郡/吴郡/江夏郡...)
├── ComState_5  ← 模板: 5赛季州UI (郡级，如巴郡/蜀郡/阴平郡...)
├── ComState_6  ← 模板: 6赛季州UI
├── ComState_7  ← 模板: 7赛季州UI
└── ComMap      ← 地图容器 (Season ctrl 切换 groupS1~groupS7)
    ├── groupS1
    │   ├── comState_1_0  ← ComState_1 的实例 (小写 c)
    │   ├── comState_1_1
    │   └── ...
    ├── groupS2
    │   ├── comState_2_0  ← ComState_2 的实例
    │   └── ...
    └── ...
```

### Lua 动态访问方式

[Act1026.lua:88-91](Assets/StreamingAssets/script/s1/panel/activity/Act1026.lua#L88-L91) 通过动态拼接实例名访问：

```lua
local function getComStateName(areaIdx)
    local curSeason = FUNCLIB.getCurSeason()
    return string.format("comState_%s_%s", curSeason, areaIdx)  -- 小写 c
end

-- 使用
local comState = mapCom:getWidgetChild(getComStateName(areaIdx))
comState:setControllerIndex("Join", STATE.IN_STATE)
```

各赛季模板差异：
- s1~s3, s6~s7: 有 `txtStateMid4` 节点，有 `Group n31`
- s4~s5: 无 `Group n31`，有 `txtStateMid` 节点（无编号）
- State controller 的选项文本随赛季不同（如 s4/s5 是郡级名称）

### 使用这些实例的脚本

仅各赛季的 `Act1026.lua` 的 `initArea()` 函数使用，无其他模块引用：

| 文件 | 关键行 |
|------|--------|
| s1/panel/activity/Act1026.lua | L88-137 |
| s2/panel/activity/Act1026.lua | L88-136 |
| s3/panel/activity/Act1026.lua | L89-137 |
| s4/panel/activity/Act1026.lua | L95-118 |
| s5/panel/activity/Act1026.lua | L95-118 |
| s6/panel/activity/Act1026.lua | L88-136 |
| s7/panel/activity/Act1026.lua | L87-154 |
| s8/panel/activity/Act1026.lua | L87-154 |
| s9/panel/activity/Act1026.lua | L87-154 |
| s1001/panel/activity/Act1026.lua | L88-136 |

### FGUI 配置中各模板的 Controller

| 模板 | State 选项 | Join 选项 |
|------|-----------|----------|
| ComState_1 | 江东,荆南,巴蜀,西凉,河北,青徐,其他 | 本州,可加入,不可加入,默认 |
| ComState_2 | 扬州,交州,巴蜀,凉州,幽州,青徐,其他 | 同上 |
| ComState_3 | 同 ComState_2 | 同上 |
| ComState_4 | 会稽郡,吴郡,江夏郡,东海郡,魏郡,陈留郡,其他 | 同上 |
| ComState_5 | 巴郡,蜀郡,阴平郡,南阳郡,魏郡,河东郡,其他 | 同上 |
| ComState_6 | 扬州,交州,益州,凉州,幽州,徐州,其他 | 同上 |
| ComState_7 | 扬州,交州,巴蜀,凉州,幽州,青徐,其他 | 同上 |

## 可复用模式

### FGUI 模板引用 vs 实例引用

当搜不到某个 FGUI 组件名时，检查两点：
1. **大小写差异**: FGUI 模板用大写开头（`ComState_1`），实例可能用小写（`comState_1_0`）
2. **动态拼接**: 实例名可能是运行时拼接的，搜 `getComStateName` 或 `getWidgetChild` 而非直接搜组件名

### 查 FGUI 组件引用的方法论

1. 先查 `.claude/fgui_hierarchy/` 确认组件是否存在、层级位置
2. 在 Lua 中搜组件名（注意大小写）
3. 搜不到 → 可能是动态拼接、模板/实例命名不同、或仅在二进制 fui.bytes 中定义
4. 搜 `getWidgetChild` 调用 + 相关函数找到实际访问路径

## 关联文件

| 角色 | 路径 |
|------|------|
| FGUI 层级文档 | `.claude/fgui_hierarchy/Act1026.md` |
| 活动面板 (s1) | `script/s1/panel/activity/Act1026.lua` |
| 活动数据管理 | `script/s1/module/act1026Mgr.lua` |
| 活动库函数 | `script/s1/panel/activity/ActLib.lua` |
| 协议 | `for_caller.s_req_act_naju_info` / `for_maker.c_req_birth_area` |
