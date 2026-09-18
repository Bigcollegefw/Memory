---
project: gameplay_cache
created: 2026-08-14
seasons: 全赛季通用（base 模块）
description: GameplayCache 全局玩家资料缓存 — 架构、写入路径、updateTime 时序机制、字段级合并
---

# 玩家信息缓存 GameplayCache (全赛季通用)

## 模块定位

**全局玩家资料收集缓存器**，不属于聊天系统，但监听大量聊天协议（聊天包里玩家信息最密集）。核心文件：

| 文件 | 角色 |
|------|------|
| base/module/gameplayCacheDataMgr.lua | 管理器（clsMgr）：`_userInfoTbl[userId] = userInfo`，注册所有协议/事件回调，批量补请求（每帧最多 20 个 s_req_speaker_info） |
| base/module/gameplayCacheLibrary.lua | 函数库（GAMEPLAY_CACHE_LIB）：`getCacheUserXxx` 读取 API + `tryReqChatUserInfo` 补请求 |

设计意图：聊天里显示玩家头像/名字/勋章时**优先取缓存统一值**，避免重复请求；任何带玩家信息的协议包都顺手抽 userInfo 入缓存。

## 核心机制

### updateTime 的来源分叉（getCacheUserInfo L96）
```lua
userInfo.updateTime = userInfoTbl.chatTime or SERVER_TIME.getCurrServerTime()
```
- 传了 chatTime（聊天协议 msgInfo）→ 用**消息发送时刻**（过去）
- 没传（事件回调、成员列表协议）→ 用**本地当前时间**（最大）

### updateCacheUserInfo 合并规则（2026-08-14 改为字段级时序保护）
```lua
local isUpdate = true
if userInfo.updateTime and userInfo.updateTime > UserChangeInfo.updateTime then
    isUpdate = false          -- 新数据比缓存旧
end
for k, v in pairs(UserChangeInfo) do
    local isnotkey
    if userInfo[k] then isnotkey = isUpdate    -- 已有字段：旧数据不覆盖
    else isnotkey = true end                    -- 缺失字段：强制补入
    if isnotkey then ... userInfo[k] = v ... end
end
```
- 已有字段受时序保护（防旧成员列表盖掉新名字）
- **缓存里没有的字段无论时序新旧都补进来**（本次修复点）
- 合并有变化 → 定时器(0.1s)批量分发 `OnUserInfoChanged`（oldUserInfo/newUserInfo 成对）

### 字段级合并特性（pairs 只遍历非 nil）
新数据没带的字段**不会动**已有字段——填过一次的字段一直在；值为 nil 的字段在 Lua 表里实际不存在。

## 写入路径速查

| 路径 | updateTime | 字段 |
|------|-----------|------|
| 自己的事件: `__init__` / `UserBaseDataChange`(改名) | currServerTime | 基础5字段 |
| `OnAdornDataChange`(换装, L120) | currServerTime | 基础5字段 + **officialMedal/officialLv/userIconTop**（`DRESSUP_LIB.getXxx() or -1` 兜底）——勋章数据权威来源，换勋章即时刷新 |
| `c_req_win_luoyang_cnt`(L134 回包, `__init__` L62 主动 s_req_win_luoyang_cnt) | currServerTime | winLuoYangCnt（战绩数据不在装扮里，走协议） |
| 聊天 record/实时协议（c_wchat_record/c_chat_world 等 ×10+） | msgInfo.chatTime | **全字段**（msgInfo 直传）——纯兜底 |
| 成员列表/玩家信息协议（c_req_speaker_info 等 ×6+） | currServerTime | 基础5字段 |

**取自己佩戴值的 API**（dressUpLibrary.lua L399-413，s1~s9+s1001 同构）：`DRESSUP_LIB.getUserOfficialMedal/getUserOfficialLv/getUserIconTop` = `getUsingAdornByAdornType(ADORN_TYPE.OFFICIAL_MEDAL/ICON_TOP)`，与 getUserIcon 同构，未佩戴/未就绪返回 nil。

**只有"玩家自己"有事件路径**（DATA_CENTER.getUserId() 只针对本人）——这是各种"自己 vs 别人缓存行为不一致"问题的根源。

## 读取方（消费模式）

chatMessage.lua `clsSrvMsg` 的 getter 全部「缓存优先，消息快照兜底」：
```lua
function clsSrvMsg:getUserOfficialMedal()
    return GAMEPLAY_CACHE_LIB.getCacheUserOfficialMedal(self:getUserId()) or self._officialMedal
end
```
缓存命中 → 同一玩家所有消息显示统一值；未命中 → 各条消息用发送时刻快照（可能不同）。同模式：getUserIconTop/getUserWinLuoYangCnt/getUserOfficialLv。

## 排查工具

- `getCacheUserInfoTbl()` 打印整表（自己 vs 别人字段对比）
- 时序问题用**裸 print + os.date 格式化**两个 updateTime 对比；`GAMEPLAY_CACHE_LIB.LOG` 会被日志系统吞
- 主动补请求：`GAMEPLAY_CACHE_LIB.tryReqChatUserInfo(userId)` / `forceReqChatUserInfos`（聊天渲染 msgObj 末尾会自动调）

## 已知边界

- 缓存值的收敛依赖两层配合：字段级时序保护（合并算法）+ 事件路径带真实值（数据来源）。只修其一：错值占位仍挡正确值 / 事件高时间戳仍整体挡消息
- UserBaseDataChange(改名)/`__init__` 仍只有基础5字段：字段级合并不破坏已有勋章字段（无害），但不参与勋章初始化
- DRESSUP_LIB 未就绪时 `or -1` 短暂占位（真值已有字段），靠装扮事件再次触发自愈覆盖
- 合并的存在性判断用 `if userInfo[k]`（真值）：-1/0 是真值安全，bool false 会被误判为缺失
- 测试 GM 指令改服务器时间 → currServerTime 异常 → 时序类怪问题（非 bug）

## 相关会话

- [gameplay_cache_2026-08-14_medal_time_guard_field_merge.md](../sessions/gameplay_cache_2026-08-14_medal_time_guard_field_merge.md) — 聊天勋章不一致排查全链路 + 时序保护改字段级合并
