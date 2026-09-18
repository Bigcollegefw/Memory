---
project: redpoint
date: 2026-09-01
seasons: 框架 s1~s9+s1001 通用；本次改动仅 s9（act1105 只存在于 s9）
description: Act1105 钓鱼活动红点三连穿透全链路实施，通用"活动红点四步接入法"首发走通
related_projects:
  - project_act1105_fishing
  - project_activity
---

# 红点系统 RedPoint (框架全赛季, 本次改动 s9) - Act1105 红点全链路实施

## 本次任务
D-1105 钓鱼活动（需求 `红点相关!B2-4`）红点三连穿透：任务/图鉴按钮 → 活动页签 → 主界面 HUD。客户端侧四步落地：红点模块 → 框架注册 → 数据请求统一 → 按钮 UI。服务端侧确认走现有 `c_sync_act_red_point` 推送（无新协议）。

## 改动文件
| 操作 | 文件路径 | 说明 |
|---|---|---|
| 新建 | s9/module/redpoint/modules/activity/act1105.lua | RP_ACT_1105：监听任务/图鉴协议算 `_hasTaskRp`/`_hasBookRp`，doHook(OnActRedPointChange)；checkHasRp() 根红点 + checkHasTaskRp()/checkHasBookRp() 按钮级 |
| 改 | s9/module/global.lua:805 | 注册 `RP_ACT_1105`（lazy=true，按活动号插在 1104/1109 之间） |
| 改 | s9/module/redpoint/modules/activity/activity.lua:27 | `CHILD_CONF[132] = { cls=RP_ACT_1105.clsRpModule }` |
| 改 | s9/panel/activity/act1105/Act1105DataMgr.lua reqData() | 统一数据入口：`s_req_collection_info` + `s_req_fish_task_info` 一起拉 |
| 改 | s9/panel/activity/act1105/Act1105.lua | InitFunc 存 `_actId` + OnActRedPointChange 监听 + updateRp() 按钮红点 |
| 改 | s9/panel/activity/act1105/Act1105Fishery.lua | 同主面板三件套（覆盖结算【返回渔场】路径的数据过期） |

## 关键决策

### 红点数据源：模块自己监听协议 vs 读 DataMgr
- **选了**: RP_ACT_1105 自己 `registerNetEvent` 两个数据协议（act1109 框架惯例）
- **原因**: 协议回包多播，请求/存储/消费天然解耦；Act1105DataMgr 只管图鉴 NEW 三态（seen/known/based），不存 bookRwd、不存任务数据，数据不够算红点
- **没选**: 红点模块查 DataMgr（需 DataMgr 扩权存任务数据 + 变更通知机制，改动大收益低）

### reqData 统一"请求"，不统一"存储"
- DataMgr.reqData() 只加发包行；本 Mgr 不消费任务数据（代码注释已注明）
- 收益：主面板/Book/Fishery 一行 `reqData()` 全刷新；开图鉴顺带刷任务红点

### 图鉴红点判定口径：与面板逐字一致 vs 数学更精确
- **选了**: `math.floor(n/N*100) >= math.floor(Target*100+0.5)`（与 Act1105Book 的 bAchieved 完全同款）
- **原因**: 按钮红点亮必须 ⇔ 窗口内显示"可领取"，玩家可见状态唯一；交叉相乘虽避开浮点但与面板口径分裂
- **没选**: `unlockedCnt >= Target*totalCnt`（0.2*15 类浮点误差 + 口径不一致）
- 任务判定 `isFinish==1 && isGot==0` = Task 窗口 rewardState=1 的同条件

### 服务端主路 + 客户端兜底是 OR 关系（实验证实）
- 实验：临时注释 CHILD_CONF + global.lua 两处注册 → 页签/HUD **仍亮**（服务端推 YES）
- 结论：外层红点（页签+MainRightUp）数据源 100% 是服务端——`_rpTbl[actId]` 只由 `c_req_act_red_point` 回包 / `c_sync_act_red_point` 推送写入；客户端子模块只在"服务端说 NO 时兜底"和"数据回包到达时反推"两个分支生效
- 客户端子模块不可替代的价值：①按钮级细粒度（服务端只有一个总 YES/NO，分不清任务/图鉴）②领奖即时熄灭（activity.lua:120 反推 _rpTbl，不等服务端推 NO）
- 此实验同时是验证服务端红点链路的最快手段

## 可复用模式

### 面板侧按钮红点三件套
```lua
-- InitFunc 末尾:
self:registerHookEvent(HOOK.HookType.OnActRedPointChange, function(self, actId)
	if actId ~= self._actId then return end
	self:updateRp()
end)
self:updateRp() -- 打开时先用模块缓存刷一次(覆盖回包先到/后到两种时序)

function clsPanel:getRpModule()
	return RED_POINT_LIB.getActRpModuleByActId(self._actId)
end

function clsPanel:updateRp()
	local rpModule = self:getRpModule()
	-- 方法存在性守卫: CHILD_CONF 未注册时 getOrCreateActModule 返回默认基类实例(无自定义方法), 直接调 nil 报错
	local bTaskRp = rpModule and rpModule.checkHasTaskRp and rpModule:checkHasTaskRp() or false
	UI_FUNCLIB.updateRedPoint(self:getWidgetChild("btnTask"), bTaskRp)
end
```

### 红点模块骨架（数据协议驱动型）
```lua
clsRpModule = RED_POINT_MODULE.clsActRpModule:Inherit()
function clsRpModule:init(...)
	Super(clsRpModule).init(self, ...)
	self._hasXxxRp = false
	self:registerNetEvent("c_xxx_info", function(self, ...)
		-- 按"可领取"条件重算 _hasXxxRp (口径锚定对应窗口的显示逻辑)
		HOOK.doHook(HOOK.HookType.OnActRedPointChange, self:getActId())
	end)
end
function clsRpModule:checkHasRp() return self._hasXxxRp end -- 根红点穿透
function clsRpModule:checkHasXxxRp() return self._hasXxxRp end -- 按钮级
```

## 注意事项
- actId ≠ actType：CHILD_CONF 键 = Activity 表行 key。1105 的 actId=**132**（`autocode/Activity.lua` [132] 行 ActType=1105，名"钓鱼一下"）
- 数据请求按"数据变化边界"放：打开面板 + 结算返回路径；协议幂等轻量，宁可多刷不易漏
- 跟服务端的话术：**接入现有 c_sync_act_red_point 推送**（"actX 接入现有推送，actId=N，奖励可领状态变化推 YES/NO"），不是新协议；需核对推送 actId 与 Activity 表一致
- MainRightUp / Activity 页签零代码：框架已监听 OnAllActRedPointChange（MainRightUp.lua:1047 updateActRP → checkHasCommonActRp）
- 协议多播：面板 / DataMgr / 红点模块同时监听同一回包互不影响，"谁请求数据、谁消费数据"解耦

## 关联文件
| 角色 | 路径 |
|---|---|
| 红点子模块(新建) | s9/module/redpoint/modules/activity/act1105.lua |
| 框架父模块 | s9/module/redpoint/modules/activity/activity.lua |
| 基类 | s9/module/redpoint/modules/base.lua (clsActRpModule:114) |
| 红点渲染 | s9/module/uifunclib.lua:2143 updateRedPoint / :2088 createRedPoint |
| HUD 消费 | s9/panel/main/MainRightUp.lua:1047 |
| 状态换算 | s9/panel/activity/ActLib.lua:423 checkHasRpByRpState (≠NO 即亮) |
| 需求 | .claude/requirements/D-1105-钓鱼小游戏.md (红点相关!B2-4, 待确认#10 B2 疑漏"可"字按可领取实现) |

## 已知问题（中性事实，已核实）
- act1105 各面板调试 print 仍在（2026-09-01 grep 核实：Book 4 处、Fishery 3 处、Task 2 处、Game 2 处 + 1 处 spine 加载失败错误日志）；其中 Game:105 是错误日志有留存价值，其余为联调残留——是否清理属提交前决策
- act1105.lua 红点模块的头部说明注释在联调中被删除（现状为纯代码无注释）
- Fishery 曾存在 btnTask/btnBook 绑反（btnTask→BOOK）问题，2026-08-31 核实已被修正