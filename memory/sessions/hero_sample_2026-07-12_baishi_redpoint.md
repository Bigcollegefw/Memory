---
project: hero_sample
date: 2026-07-12
seasons: 仅 s1
description: 给主界面 btnBaiShi 按钮加红点（首次可拜师 或 有可领功名奖励），先做客户端算(方案A)后转服务端推(方案B)瘦身
related_projects:
  - project_hero_sample
  - project_ui_panel_pattern
---

# 拜师系统 (仅 s1) - 主界面 btnBaiShi 红点

## 本次任务
给主界面 `comActivity/btnBaiShi` 按钮加红点：**从未完成首次拜师** 或 **有可领取的功名排行奖励** 时亮，拜师后首次红点永久消失。

## 最终架构（方案B：服务端推红点，和 FAME_DATA_MGR 一致）

```
主界面解锁 → MainRightUp:updateHeroSampleBtn → updateHeroSampleRP
   → HERO_SAMPLE_DATA_MGR.getInst() 首次建 mgr → __init__ 内 reqData() 发 s_req_hsample_redpoint
   → checkHasRp() 初始 false, 红点灭
服务端回/推 c_sync_hsample_redpoint(tag) → _redPoint=tag → HOOK.doHook(OnHeroSampleRedPointChange)
   → MainRightUp:updateHeroSampleRP → UI_FUNCLIB.updateRedPoint(ComRedPoint, checkHasRp())
```

### 消红点：动作后客户端要主动补发 s_req_hsample_redpoint（重要）
**服务端不会在玩家解决红点条件后自动清红点**，需要客户端在"消除红点的动作"发生后主动再发一次 `s_req_hsample_redpoint()` 触发服务端重判 → 推回 `c_sync_hsample_redpoint(false)` → 红点灭。

- 已加：`HeroSample.lua` 面板 `c_select_sample_hero`(首次拜师完成) 监听末尾 `for_caller.s_req_hsample_redpoint()`（[L63](../../Assets/StreamingAssets/script/s1/panel/heroSample/HeroSample.lua)）→ 拜师后清"首次可拜师"红点。
- `s_req_hsample_redpoint` 是**双向用途**：既拉初始状态，也用来在动作后"戳"服务端重推最新（清）红点。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 新建 | `s1/module/heroSampleDataMgr.lua` | HERO_SAMPLE_DATA_MGR 全局单例。方案B瘦身后只：监听 `c_sync_hsample_redpoint(tag)`→存`_redPoint`→抛钩子；`reqData()`发`s_req_hsample_redpoint`；`checkHasRp()`返回`_redPoint`；`__init__`内调`reqData()` |
| 新建 | `s1/module/globalMgrExtraDefinition.lua` | 季节扩展注册 `HERO_SAMPLE_DATA` 类型（s1 原本无此文件） |
| Edit | `s1/module/global.lua` | ACT_DATA_MGR 旁加 `{ modName="HERO_SAMPLE_DATA_MGR", fileName="module/heroSampleDataMgr.lua", lazy=true }` |
| Edit | `base/module/hook/normalHook.lua` | 枚举末尾追加 `"OnHeroSampleRedPointChange"`（base 跨赛季文件，append-only 低风险） |
| Edit | `s1/panel/main/MainRightUp.lua` | `updateHeroSampleBtn` 解锁时调 `updateHeroSampleRP`；新增 `updateHeroSampleRP`(读 checkHasRp 刷 ComRedPoint)；regEvents 注册 `OnHeroSampleRedPointChange`→`updateHeroSampleRP` |
| Edit | `s1/panel/heroSample/HeroSample.lua` | `c_select_sample_hero`(首次拜师)监听末尾 L63 加 `for_caller.s_req_hsample_redpoint()`，动作后戳服务端重推清红点 |

## 关键决策

### 方案A(客户端算) → 方案B(服务端推)
- **最初方案A**：拜师无专门红点协议，只能监听 `c_req_hero_sample_info`/`c_select_sample_hero`/`c_got_sample_hero_rankrwd` 缓存 `curSampleHeroType/gotList/curArmyRank`，`checkHasRp` 自己判 `curSampleHeroType<=0` 或遍历功名表算可领奖励，并用 `onServerTimeChanged→reqData` 兜底刷新。
- **后转方案B**：服务端加了红点协议后，客户端只读 `_redPoint` 不算，删掉全部业务监听/缓存/计算/兜底。**收益**：不碰 -1 坑、不遍历功名表、领奖拜师后实时准确、代码 68 行→25 行。
- **参考**：FAME_DATA_MGR（功名系统 s4~s9）就是方案B，`c_req_gongming_redpoint(redPoint)`→`getRedPoint()` 只读。

### 全局 mgr TYPE 注册走"季节扩展"而非"base 枚举"
- **两条路**：① base `globalMgr.lua` 的 TYPE 枚举（FAME_DATA_MGR 走这条，跨赛季）；② `s<赛季>/module/globalMgrExtraDefinition.lua` 的 `TYPE_DEFINITION`+`genTypeConfTbl`（s8/s9 的 SOLDIER_EQUIP_MGR 走这条，赛季本地）。
- **选②**：拜师是 s1 专属，不污染 base 跨赛季文件。两条路都可行。

## 可复用模式

### 主界面 comActivity 按钮红点三要素（MainRightUp.lua）
```lua
-- ① 取红点节点  ② 调统一接口  ③ 布尔来自数据源
UI_FUNCLIB.updateRedPoint(self:getWidgetChild("comActivity", "btnXxx", "红点节点"), 布尔值)
```
- `UI_FUNCLIB.updateRedPoint(com, bCreate)`：bCreate=true 建红点(内部 createRedPoint 动态塞 ComPointTips)，false 清除。
- **红点节点名各按钮不一**：大部分是小写 `comRedPoint`，**btnBaiShi/bthGongMing 是大写 `ComRedPoint`**，取节点必须用真名。

### 全局 DataMgr 红点模式（仿 FAME_DATA_MGR / ACT_DATA_MGR）
```lua
clsMgr = GLOBAL_MGR.clsMgrBase:Inherit()
function clsMgr:__init__()
    Super(clsMgr).__init__(self)
    self._name = "XXX_DATA_MGR"
    self:registerNetEvent("c_xxx_redpoint", function(self, tag)
        self._redPoint = tag
        HOOK.doHook(HOOK.HookType.OnXxxRedPointChange)   -- 抛钩子
    end)
    self:reqData()                                        -- __init__ 内首拉
end
function clsMgr:reqData() for_caller.s_req_xxx_redpoint() end
function clsMgr:checkHasRp() return self._redPoint or false end
function getInst() return GLOBAL_MGR.getMgr(GLOBAL_MGR.TYPE.XXX_DATA) end
```
- MainRightUp 侧 `registerHookEvent(HOOK.HookType.OnXxxRedPointChange, self.updateXxxRP)` 收钩子刷红点。
- **注意拆分**：拉数据(reqData)和刷红点(updateXxxRP 只读)必须分开，否则"拉→回包→钩子→刷新→再拉"会死循环。__init__ 负责首拉后，MainRightUp 不要再显式 reqData（会双发）。

### 新增全局 mgr 的注册步骤（季节扩展路线）
1. 建 mgr 文件（继承 `GLOBAL_MGR.clsMgrBase`，含 `getInst()`→`GLOBAL_MGR.getMgr(TYPE.XXX)`）
2. `s<赛季>/module/globalMgrExtraDefinition.lua`：`TYPE_DEFINITION={"XXX"}` + `genTypeConfTbl` 返回 `{[TYPE.XXX]=function() return XXX_MGR.clsMgr end}`（此文件在登录 `updateGlobalMgrSeasonConf` 时经 `getCurSeason()` 拼路径加载）
3. `s<赛季>/module/global.lua` 加 modName 声明

## 注意事项（踩坑）
- **服务端对"从没拜师"的号下发 `curSampleHeroType = -1`（不是 0）**。方案A判 `== 0` 会漏，必须 `<= 0`（覆盖 -1/0/nil，与面板 `curSampleHeroType > 0` 判已拜师对齐）。
- **新增 .lua 文件必须完全重启客户端重新登录才生效**：季节扩展 `updateGlobalMgrSeasonConf` 和 s1/global.lua 的 dofile 都在登录时(`enterGame/base.lua:213` onLoginRes res==1)执行，热重载不生效。
- **两层懒加载**：①global.lua `lazy=true` → mgr 文件首次访问 `XXX_MGR.xxx` 才执行；②实例在首次 `GLOBAL_MGR.getMgr` 才 New(→__init__注册协议监听)。**拜师没解锁则 updateHeroSampleBtn 提前 return，mgr 永不创建**。
- **registerNetEvent 支持同协议多监听**：底层 `PTO_HOOK.addHook` 追加式，重复警告只在同一 eventHandler 内触发；mgr 和面板各自 eventHandler 都能收同一协议（面板仍用 `c_req_hero_sample_info` 渲染奖励列表，不受影响）。
- **`onServerTimeChanged` 时机**：登录、进场景/切场景、重连（`serverTime.lua` onSyncTime→doHook），非固定心跳。方案A拿它兜底刷新；方案B有服务端推送，不需要。

## 关联文件
| 角色 | 路径 |
|------|------|
| mgr（新建） | `s1/module/heroSampleDataMgr.lua` |
| 季节扩展（新建） | `s1/module/globalMgrExtraDefinition.lua` |
| 模块声明 | `s1/module/global.lua`（HERO_SAMPLE_DATA_MGR 条目） |
| 钩子枚举 | `base/module/hook/normalHook.lua`（OnHeroSampleRedPointChange） |
| 主界面按钮 | `s1/panel/main/MainRightUp.lua`（updateHeroSampleBtn/updateHeroSampleRP，btnConf `btnBaiShi` L982） |
| 面板 | `s1/panel/heroSample/HeroSample.lua`（未改，仍用 c_req_hero_sample_info） |
| 全局 mgr 框架 | `base/module/data/globalMgr.lua`（TYPE/TYPE_CONF/getMgr/clsMgrBase:registerNetEvent） |
| 红点接口 | `s1/module/uifunclib.lua`（updateRedPoint L1958 / createRedPoint L1901） |
| 参考实现 | `s9/module/fame/fameDataMgr.lua`（FAME_DATA_MGR 方案B样板），`s9/panel/main/MainUI.lua:399`（bthGongMing 红点） |
| 红点节点 | FGUI Main 包 `ButtonBaiShi` → 子节点 `ComRedPoint`（大写） |

## 协议清单
| 协议 | 参数 | 用途 |
|------|------|------|
| `s_req_hsample_redpoint` | 无参 | **双向**：①主动请求拜师红点状态；②动作后补发以触发服务端重判、推回最新(清)红点 |
| `c_sync_hsample_redpoint` | `tag`(bool) | 服务端下发/推送红点标志（方案B，netpconf id 约 2205） |
| `s_req_hero_sample_info`/`c_req_hero_sample_info` | 回包 `(openTag, curSampleHeroType, leftCD, gotList, curArmyRank, curScore, dailyScore, recList)` | 面板数据（未拜师 curSampleHeroType=-1） |
| `c_select_sample_hero` | `(heroType, sampleHType, tag)` | 首次拜师 |
| `c_got_sample_hero_rankrwd` | `(rank, tag)` | 领功名奖励 |

## 后续工作
- [ ] mgr `__init__` 内 `print("c_sync_hsample_redpoint", tag)` 是调试打印，验证后删除
- [ ] 四状态真机验证：未拜师亮 / 拜师后灭 / 有奖励亮 / 领完灭（全由服务端 tag 决定）
- [ ] **确认领奖是否也需补发 `s_req_hsample_redpoint()` 清红点**：目前只在 `c_select_sample_hero`(首次拜师)后补发，`c_got_sample_hero_rankrwd`(领奖)后若红点不自动清，需同样在其监听里补发
- [ ] 如需给 bthGongMing（功名，s1 当前隐藏）也做主界面红点，可复用同套 DataMgr 模式（参考 FAME_DATA_MGR）
