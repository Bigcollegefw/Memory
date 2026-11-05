---
project: rank
seasons: s1~s9, s1001（本次细节以 s8 为准）
---

# 排行榜 (Rank)

## 面板结构
- 面板: `s*/panel/Rank/Rank.lua`，类名 `clsPanel`，入口 `PANEL.create(nil, "RANK", state, ...)`
- 顶部菜单三页: PERSONAL(个人) / UNION(联盟) / SIDE(阵营)，每页下的 tab 按钮在 `listRank` GList

## 核心概念

### STATE（tab 状态号，Rank.lua local）
```lua
STATE = { PLAYER=1, UNION_DPS=2, UNION_REPUTE=3, USER_POWER=4, USER_BP=5,
          USER_OCC=99999, BANDIT_KILL=7, ... USER_FENGHUA=16 }
```
- 普通榜 state 映射到服务端 `COM_RANK_TYPE`，走通用协议 `s_req_rank_list`
- **USER_OCC = 99999 是 client only const**：不映射服务端类型，走专门的首占协议。99999 大数是为了不与真实 state 值(1~16)撞号
- OCC = **occupy（占领）**；firocc = **first occupy（首占）**

### 三个关键映射表
| 表 | 作用 |
|----|------|
| `STATE_TO_BTN` | state → {GList名, 按钮下标}，InitFunc 模拟点击定位 tab |
| `STATE_TO_TYPE` | state → 服务端 rankType（USER_OCC 除外） |
| `BTN_LIST_IDX` | tab 在 listRank 里的下标（USER_OCC = 3，个人页第4个） |

## 首占榜（资源地首占榜）机制

- 页签等级范围: `OCC_MIN_DISPLAY_LV(6) ~ math.min(getMaxResGroundLev()(=15), maxLev+1)`
- `maxLev` = 全服最高首占等级（rglev 回包）；**页签开到 maxLev+1** 是把"下一个还没人首占的等级"也露出来
- `setOccLev()` 有副作用：设 `_occLev` 时会把 `_occMaxLev` 也抬到至少 6
- 协议:
  - `s_req_firocc_rglev` → `c_req_firocc_rglev(maxLev, levList)` 查全服最高首占 + 红点等级表
  - `s_req_firocc_rgrank(lev)` → `c_req_firocc_rgrank(lev, selfInfo, rankList, maxOccLev)` 查某等级榜单，**回包 lev = 请求 lev**（用于乱序匹配）
- `c_req_firocc_rgrank` 回包原版 else 分支是"乱序同步"机制（lev ≠ _occLev 时 setOccLev(lev)+重发），把回声误当服务端状态——两个不同 lev 请求同时在飞时无限乒乓；**2026-08-19 已在全部赛季（s1~s9+s1001）删除该分支**，过期回声直接丢弃，只认 `lev == _occLev`

## 外部跳转 Rank 定位页签
```lua
local RANK_STATE_XXX = <state值>   -- STATE 是 local，外部硬编码（先例 EleganceMainUI 的 FENGHUA=16）
PANEL.create(nil, "RANK", RANK_STATE_XXX)
```
InitFunc 流程: 设置 state → 发 rglev 请求 → `btn:callTouchUpFunc()` 模拟点击 tab → switchShowType 发榜单请求。**模拟点击发生在 rglev 回包之前**（同帧异步不可能返回），任何依赖 maxLev 的定位逻辑都要考虑这个时序。

## 已知时序特性（已核实）
- 手点首占 tab 的回调会先 `setOccLev(self._occMaxLev)` 定位最高等级（s8 起该行包在 `_rglevReady` 条件内，防止模拟点击时用未初始化的 _occMaxLev 覆盖外部传入等级）

## _btnListIdx 动态下标体系 (2026-09-14 r78198/78206/78208, chengwei.zhang, #111791 全服战力排行)
- **改动**: `initButtonList` 建按钮时动态记录 `self._btnListIdx[state] = idx`，`InitFunc/updateBtn/setListButtonFunc/updateFirstOccRp` 全部改读它，替代硬编码 `BTN_LIST_IDX` 常量表（该表仍在文件里但 STATE_TO_BTN 之外已无人用）
- **动机**: 风华 tab 有 `isFenghuaClose()` 条件插入，硬编码下标在屏蔽风华的地区会错位（新 CROSS_DPS=17 全服榜排在风华后，风华关闭时下标漂移）
- **已知坑**: `USER_HARM(12)/USER_THARM(13)` 在 STATE_TO_BTN 里借 USER_BP 的下标（无独立按钮），重构后 `_btnListIdx[12]=nil`。路径: 战功tab → btnMerit 下拉选伤害 → updateBpList 设 _state=12 → OnUnionInfoChanged 钩子(425行) → updatePanel → onBtnRankTouchUp(12,true) → updateBtn → getItemAt(nil) → GetChildAt(nil) SLua 报错。s1/s5/s9 三份同款代码都有此隐患
- 教训: 把"下标来源"从静态表挪到建按钮时注册，会丢失 STATE_TO_BTN 里的别名映射（harm→BP）；新增无按钮 state 时同理
- **坑2: 阵营页文字↔榜单配对被翻转**。文案: 37509=阵营积分/37652=所属州积分/7640=联盟积分；视图: UNION_CAMP_SCORE→State5(阵营-联盟积分)、POWER_SCORE→State6(阵营-势力积分)。s4 鼻祖配对(=s9 重构前): 37652→POWER_SCORE、7640→UNION_CAMP_SCORE，靠 BTN_LIST_IDX.POWER_SCORE=1/UNION_SCORE=2 的"错位"常量实现；重构按创建顺序登记后翻转成 37652→UNION_CAMP_SCORE、7640→POWER_SCORE，"所属州积分"tab 打开联盟榜。修法=对调两行 createBtn 的 state 参数(保持 tab 顺序)，s5~s9 五个赛季同款

## 相关会话
- [resGround_2026-08-17_occ_rank_button.md](sessions/resGround_2026-08-17_occ_rank_button.md) — 资源地跳转首占榜按钮 + 等级页签定位，含三轮时序踩坑全过程 (s8)
- [rank_2026-08-19_rgrank_elseif_pingpong.md](sessions/rank_2026-08-19_rgrank_elseif_pingpong.md) — rgrank 7↔6 死循环：elseif 乱序同步乒乓根治 + 回声字段语义辨析 + 弱网分析 (s1~s9+s1001)
