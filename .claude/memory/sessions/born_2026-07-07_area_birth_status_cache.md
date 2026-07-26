---
project: born
date: 2026-07-07
seasons: s1~s9, s1001 通用
description: area_birth_status 协议缓存收归 USER_DATA_MGR，完善 ChoosePlace 和 Act1026 中 comStateMem 渲染
related_projects:
  - project_union
---

# Born 选洲/出生州 (s1) - area_birth_status 协议缓存与 comStateMem 渲染

## 本次任务
将 `c_req_area_birth_status` 协议数据集中缓存在 USER_DATA_MGR，完善 ChoosePlace 和 Act1026 中 comStateMem 组件的拥挤度颜色渲染和点击提示。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 新增 getter | `s1/module/userDataMgr.lua:154-156` | `getAreaBirthStatus(areaId)` 从 `_areaBirthStatus` 缓存读取 |
| 新增 | `s1/panel/choosePlace/birth.lua:17` | `for_caller.s_req_area_birth_status()` 初始选州时发请求 |
| 修改 | `s1/panel/choosePlace/ChoosePlace.lua:71-72` | 从 USER_DATA_MGR 缓存读 status 设置 comStateMem 颜色 |
| 修改 | `s1/panel/choosePlace/ChoosePlace.lua:75` | `iconNode:setTouchEnabled(true)` 修复 Graph 不可点击 |
| 新增 | `s1/panel/choosePlace/ChoosePlace.lua:100-111` | `c_req_area_birth_status` 回调刷新 comStateMem |
| 修改 | `s1/panel/union/UnionJoin.lua:32` | 恢复 `for_caller.s_req_area_birth_status()` 请求 |
| 重写回调 | `s1/panel/activity/Act1026.lua:177-213` | 回调中调用 `refreshComStateMem()` 刷新所有州 |
| 新增函数 | `s1/panel/activity/Act1026.lua:189-211` | `refreshComStateMem()` 遍历 areaIdx 0-5 设置 6×6 comStateMem |

## 核心数据流

```
协议: s_req_area_birth_status() (无参)
响应: c_req_area_birth_status(areaBirthStatus)
  areaBirthStatus: [{areaIdx, status}, ...]
  status: 1=绿色, 2=橙色, 3=红色 (ComStateMem.color: 0=绿,1=橙,2=红)

发送方:
  - birth.lua: 初始选州时
  - UnionJoin.lua: 联盟加入面板打开时
  - Act1026.lua: 活动面板打开时

接收/缓存: USER_DATA_MGR.__init__ 注册监听 → _areaBirthStatus[areaIdx] = status

消费方: 各面板从 USER_DATA_MGR.getInst():getAreaBirthStatus(areaIdx) 读取
```

## ComStateMem FGUI 组件

定义在 `Common` 包: `ctrl: color[绿色,橙色,红色] scale[大,小]`
- 子节点: `iconRen1~6` (6个Image), `click` (Graph)
- **Graph 节点默认 touchEnabled=false，需手动 `setTouchEnabled(true)` 才能响应点击**

## ChoosePlace vs Act1026 的 comStateMem 布局差异

| | ChoosePlace | Act1026 |
|---|---|---|
| 州数量 | 6 个一级州 (0-5) | 6 个一级州 (0-5) |
| 每州 comStateMem 数 | **1 个** | **6 个** (comStateMem0~5) |
| 定位路径 | `imgBg` → `recom{btn}` → `comStateMem` | `comMap` → `comState_{season}_{areaIdx}` → `comStateMem{i}` |
| 遍历方式 | `for state, conf in pairs(STATE_CONF)` | `for areaIdx = 0, 5` + 内层 `for i = 0, 5` |

## 关键决策

### 1. 缓存位置: USER_DATA_MGR 而非 UnionDataMgr
- **选了**: USER_DATA_MGR
- **原因**: `area_birth_status` 是关于全州拥挤度的数据，不是联盟专属数据；USER_DATA_MGR 已在 `__init__` 中注册了监听，只需补 getter
- **没选**: UnionDataMgr（虽然已有 listener 和 getter，但数据域不匹配）、dataCenter（职责是本地数据预加载，不适合放服务端协议缓存）

### 2. 发送时机: 各消费面板自己发，而非集中预加载
- **选了**: birth.lua / UnionJoin / Act1026 各自在 InitFunc 发请求
- **原因**: 改动最小，不影响跨赛季共享的 enterGame flow；遵循现有 MGR 被动监听 + 面板主动请求的模式
- **没选**: `afterLoadData` 中集中发（dataCenter 职责不匹配）、`OnPreLoadDataLoaded` Hook（已尝试但用户觉得不够直接）
- **代价**: 首次打开某面板时 USER_DATA_MGR 缓存可能为 nil（冷启动），第二次打开才有数据

### 3. comStateMem 点击失效: Graph 默认不响应触摸
- **原因**: FGUI 中 Button 默认 touchEnabled=true，Graph/Image 默认 false
- **修复**: `iconNode:setTouchEnabled(true)` 必须在 `setTouchUpFunc` 之前调用
- **层级遮挡**: Born 面板中 `imgRange` Graph 覆盖在 `imgBg` 之上，拦截了所有触摸事件

## 关联文件
| 角色 | 路径 |
|------|------|
| 数据表 (autocode) | `autocode/Born.lua` |
| 协议定义 | `s1/common/protocol/area/c_req_area_birth_status.pto` |
| 协议定义 | `s1/common/protocol/area/s_req_area_birth_status.pto` |
| 表结构定义 | `s1/common/protocol/tbl/area_birth_status.tbl` |
| 缓存 MGR | `s1/module/userDataMgr.lua` |
| 初始选州 Panel | `s1/panel/choosePlace/ChoosePlace.lua` |
| 初始选州 Logic | `s1/panel/choosePlace/birth.lua` |
| 联盟加入 Panel | `s1/panel/union/UnionJoin.lua` |
| 活动 Panel | `s1/panel/activity/Act1026.lua` |
| FGUI 层级 | `.claude/fgui_hierarchy/Born.md` (Born/Born1001/ComBorn 等) |
| FGUI 层级 | `.claude/fgui_hierarchy/Common.md` (ComStateMem) |
| FGUI 层级 | `.claude/fgui_hierarchy/Act1026.md` (comState_1_0~7) |
| EnterGame 流程 | `base/module/enterGame/base.lua` (CHOOSE_PLACE 创建时机) |
