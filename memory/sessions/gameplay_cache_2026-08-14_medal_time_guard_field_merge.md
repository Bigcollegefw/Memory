---
project: gameplay_cache
date: 2026-08-14
seasons: 全赛季通用（改动在 base/module，各赛季 chatMessage 同构）
description: 聊天官方勋章同一玩家显示不一致排查——GameplayCache 时序保护整体拒绝导致"自己"缓存缺 officialMedal，updateCacheUserInfo 改字段级时序保护修复
related_projects:
  - project_dressup
  - project_ui_panel_pattern
---

# 玩家信息缓存 GameplayCache - 勋章不一致排查与字段级时序保护

## 本次任务
聊天频道同一玩家（自己）两条消息的官方勋章 getter 返回值不同（22003/22001），逐层排查定位到 GameplayCache 时序保护把聊天协议带来的 officialMedal 整体拒绝，最终把 `updateCacheUserInfo` 改为字段级时序保护。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 修改 | base/module/gameplayCacheDataMgr.lua | `updateCacheUserInfo`(L338)：时序保护从「整体 return false 拒绝」改为「字段级」——`isUpdate` 标记；已有字段受时序保护不更新，**缺失字段（缓存里没有的）强制补入**。原版 `GAMEPLAY_CACHE_LIB.LOG` 一并删除 |
| 修改 | base/module/gameplayCacheDataMgr.lua | `OnAdornDataChange`(L120) 补 officialMedal/officialLv/userIconTop 三字段（`DRESSUP_LIB.getUserOfficialMedal() or -1` 兜底）；`__init__`(L62) 主动 `s_req_win_luoyang_cnt()` + `c_req_win_luoyang_cnt`(L134) 回包写 winLuoYangCnt |
| 修改 | s1~s9+s1001/panel/dressUpLibrary.lua L399-413 | DRESSUP_LIB 新增 `getUserOfficialMedal/getUserOfficialLv/getUserIconTop`（`getUsingAdornByAdornType(ADORN_TYPE.XXX)` 取当下佩戴值，与 getUserIcon 同构）|
| 已清理 | s8/panel/chat/chatLibrary.lua | `MEDAL_DBG` print + `printtable(msgObj)` 调试输出已删除（2026-08-14 复核确认，全文件无残留） |

## 排查链（过程可复用）
1. 现象：`MEDAL_DBG` 打印同一玩家两条消息 getter 值不同（22003 vs 22001）
2. `getUserOfficialMedal()`（chatMessage.lua:199）= `getCacheUserOfficialMedal(uid) or self._officialMedal` —— **缓存优先，消息快照兜底**
3. 打印 getter 返回值 == `msgObj._officialMedal` → 走了兜底 → 缓存没命中
4. 打印整个 `_userInfoTbl` → **只有"自己"缺 officialMedal/officialLv/userIconTop/winLuoYangCnt 四字段，别人都有（哪怕是 -1）**
5. 注释原时序保护（原 L351-354）→ 表全了 → 时序保护是元凶
6. `[TIME_GUARD]` 日期格式化打印确认数值：cache=08-14 14:52（当前） > new=08-13 18:27（消息），delta≈20.4 小时

## 根因（三层叠加，只有"玩家自己"中招）
1. **事件路径写"自己"**（`__init__` L51 / `UserBaseDataChange` L106 / `OnAdornDataChange` L118）：构造 userInfoTbl 时漏填 officialMedal 等4字段，且没传 chatTime → `getCacheUserInfo` L96 走 `or` 后半段 → **updateTime = currServerTime（当前，最大）**
2. **聊天协议写"自己"**（c_wchat_record/c_chat_world 等）：msgInfo 带 officialMedal，updateTime = msgInfo.chatTime（消息发送时刻，过去、较小）
3. **原时序保护**：cache.updateTime(当前) > new.updateTime(过去) → 整体 return false → 带 officialMedal 的数据被当"旧数据"整体拒掉
4. 别人不中招：没有事件路径（`DATA_CENTER.getUserId()` 只触发本人），只走协议，updateTime=chatTime 递增合并，自己不跟自己冲突

## 第二层修复（同日后续）：数据源换位
字段级时序保护后仍卡一个场景：缓存 officialMedal=-1（占位/过时值）且 updateTime 较新(1000)时，带真实值 22003 的旧消息(980)进不来（-1 是已有字段被保护）→ 明明戴着勋章不显示，必须重发消息(chatTime>1000)才能覆盖。
- **本质**: 时间戳权威性(1000 最新)与数据权威性(-1 错值)脱节；且"戴上勋章"是本地动作，修复前缓存唯一数据源是聊天消息快照，感知不到换装。
- **修复**: ① DRESSUP_LIB 新增三个 getter 取当下佩戴值；② OnAdornDataChange 带上三字段；③ winLuoYangCnt 走协议主动拉。缓存数据源从"消息快照"换为"本地装扮数据/协议"，换勋章即时刷新。
- **时序保护语义反转**: 缓存持有最新真实值后，挡住旧消息恰恰正确（历史快照不该覆盖当前状态）——从帮凶变守门员。
- **两层配合的不变式**: 缓存值 = 最大 updateTime 那次写入的值，而最大 updateTime 的写入（装扮事件 currServerTime）必带真实值 → 稳定收敛。

## 关键决策
### 修复方案
- **选了**: `updateCacheUserInfo` 字段级时序保护：`isUpdate` 标记代替整体 return false；循环内已有字段（`userInfo[k]` 非 nil）受 isUpdate 保护，缺失字段 `isnotkey=true` 强制补入
- **原因**: 既让缺失的 officialMedal 补进来，又保留时序保护原意（旧数据不覆盖已有字段，如旧成员列表盖新名字）；最小改动，不动各写入方
- **没选**:
  - 直接注释时序保护（仅验证用；会放开所有旧覆盖新场景）
  - 给 OnAdornDataChange 等事件补 officialMedal 字段（治本但需查 DRESSUP_LIB 取值 API；本次未做，见注意事项）

## 可复用模式

### 缓存写入路径全景（gameplayCacheDataMgr regEvents）
| 路径 | updateTime | 字段完整度 |
|------|-----------|-----------|
| 自己的事件: `__init__`(L51)/`UserBaseDataChange`(L106)/`OnAdornDataChange`(L118) | currServerTime（没传 chatTime） | **只有基础5字段**（userId/gender/name/icon/iconFrame） |
| 聊天 record/实时协议: c_wchat_record/c_uchat_record/c_achat_record/c_pchat_record/c_gchat_record/c_wuchao_chat_record/c_srv_wchat_record/c_league_chat_record/c_chat_world 等 | msgInfo.chatTime | **直接传 msgInfo，字段最全**（含 officialMedal/officialLv/userIconTop/winLuoYangCnt） |
| 成员列表/玩家信息协议: c_req_union_member_list/c_req_speaker_info/c_req_other_user_info/c_gchat_member_list/c_wuchao_chat_mlist 等 | currServerTime（没传 chatTime） | 基础5字段 |

`getCacheUserInfo` L96: `updateTime = userInfoTbl.chatTime or SERVER_TIME.getCurrServerTime()` —— **updateTime 来源分叉的根源**。cache 的 updateTime 是本地写入瞬间现打的时间戳，不是服务端字段。

### 消息对象 getter「缓存优先」模式（chatMessage.lua clsSrvMsg L186-205）
`getUserOfficialMedal/Lv`、`getUserIconTop`、`getUserWinLuoYangCnt` = `GAMEPLAY_CACHE_LIB.getCacheUserXxx(uid) or self._xxx`。缓存命中 → 所有消息显示统一值；未命中 → 用该消息发送时刻的快照（不同消息可能不同）。

### 排查「缓存 vs 消息快照」类问题的打印法
1. `updateCacheUserInfo` 入口打印写入的 userId + 关键字段（所有写入路径的汇聚点）
2. 时序保护处用裸 print 打 cache/new 两个 updateTime + `os.date("%m-%d %H:%M:%S", ts)` 格式化（`GAMEPLAY_CACHE_LIB.LOG` 会被日志系统吞，控制台看不到）
3. `getCacheUserInfoTbl` 打印整表对比"自己 vs 别人"的字段差异

## 注意事项
- **测试环境特有（非 bug）**: 测试用 GM 指令修改服务器时间会导致 currServerTime 异常，引发缓存时序类奇怪问题。正常情况不用考虑；测试反馈此类问题先确认是否用过改时间指令（用户确认本次最终逻辑正常）
- `if userInfo[k] then` 真值判断：Lua 中 -1/0 都是真值，当前字段全为数字/string/table 所以安全；若未来出现 bool false 合法值字段会被误判为"缺失"强制覆盖，届时应改 `~= nil`
- 【已修复，见「第二层修复」】OnAdornDataChange 已补 officialMedal/officialLv/userIconTop，winLuoYangCnt 走 c_req_win_luoyang_cnt 主动请求——换勋章即时刷新，不再依赖发消息
- UserBaseDataChange(改名)/__init__ 仍只有基础5字段：字段级合并不破坏已有勋章字段（无害），但也不参与勋章初始化（初始值靠装扮事件/消息兜底）
- DRESSUP_LIB 未就绪窗口内 `or -1` 会短暂占位（真值已有字段），靠装扮数据就绪后再触发 OnAdornDataChange 自愈覆盖
- Lua 的 `self` 不是关键字是普通参数名；CHAT_LIB.setChatMsgList(self,args) 是点号调用，面板实例由调用方（Chat.lua updateMsgPanel）显式传入——函数库"借用"面板 self 的委托模式

## 关联文件
| 角色 | 路径 |
|------|------|
| 修改 | base/module/gameplayCacheDataMgr.lua（updateCacheUserInfo L338 / getCacheUserInfo L86 / regEvents L104）|
| 消息 getter | s8/module/chat/chatMessage.lua L186-205（各赛季同构）|
| 显示消费 | s8/panel/chat/chatLibrary.lua `updateComIconOfficial` L3034 |
| 缓存读取 API | base/module/gameplayCacheLibrary.lua `getCacheUserOfficialMedal` L110 |
| 消息列表主入口 | s8/panel/chat/chatLibrary.lua `setChatMsgList` L3083（≈970行，虚拟列表 provider/renderer）|
