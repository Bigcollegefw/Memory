---
project: champion_auction
date: 2026-08-11
seasons: 修改在 s9；经验通用于 s4~s9 冠军拍卖；联盟批量竞价(UnionBatchAuction)同源 bug 对照 s1~s9+s1001
description: 冠军拍卖批量竞价多 bug 排查与修复 — 别名污染/存档key失效/星石计价/n75偏移；澄清 AI 审查三条结论
related_projects:
  - project_champion_auction
  - project_union
---

# 冠军拍卖批量竞价 (s9 为主) — AI 审查缺陷排查与修复

## 本次任务

针对 AI 审查报告的「冠军拍卖核心交互缺陷（错误竞价/漏拍/自动竞价不可用）」，重读代码逐条核实，修复真 bug，澄清误报，并连带查出存档 key 失效、联盟拍卖同源祖传 bug 等。

## 核心结论：AI 审查三条

| 审查结论 | 实际 | 说明 |
|---------|------|------|
| 自动竞价不可用 | **误报** | 冠军拍卖本就无自动竞价功能（联盟有 autoAddPrice，冠军无）。Oper/Buy 强制 `IsAuto=0`。AI 把联盟逻辑套过来了 |
| 漏拍 | **需求非 bug** | 「批量竞价按当前页签提交」是策划需求。提交/总价/空校验三处都基于当前页 `self._itemList` 是正确的 |
| 错误竞价(星石翻倍) | **需求非 bug** | 「有技能星石不需要价格翻倍」是策划需求。Batch/Buy/Oper 三处统一不翻倍 |

真 bug 是另外几个：别名污染、存档 key 失效（已修）；n75 PAGE 偏移（s8，方案已定）。

## 改动文件（s9，已确认完成）

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `s9/panel/championAuction/ChampionBatchAuction.lua` | ① loadAuctionItemList else 别名→复制循环 ② 存档key 改 getCurAuctionStartTime + 抽 getSaveId ③ fileName 换 CHAMPION_AUCTION_BATCH_ITEM ④ 空校验改当前页维度 |
| 改 | `s9/panel/championAuction/championAuctionDataMgr.lua` | 新增 getTimeInWeek / getEndTime / getStageStartTime / getCurAuctionStartTime |
| 改 | `s9/panel/championAuction/ChampionAuctionBuy.lua` | 星石技能翻倍注释（L50-51） |
| 改 | `s9/panel/championAuction/ChampionAuctionOper.lua` | 星石技能翻倍注释（L90-91） |

## 关键 bug 与修复

### Bug1：别名污染（联盟同源祖传 bug）

- **位置**: `ChampionBatchAuction.lua` loadAuctionItemList else 分支
- **原代码**: `self._chooseItemData = self._needAuctionItemList`（别名，三名字同一张表）
- **链路**: initData L88 `self._needAuctionItemList = getMgr():getNeedAuctionItemList()`（竞拍期 DataMgr 直接返回内部表**引用**，不是副本）→ 首次进入无存档走 else → 别名 → 取消勾选写 `_chooseItemData[auId]=nil`（[itemRenderer L380](../../Assets/StreamingAssets/script/s9/panel/championAuction/ChampionBatchAuction.lua#L380)）→ **写穿 DataMgr 内部表** → saveAuctionItemList 遍历被污染的 `_needAuctionItemList`，被取消的 auId 遍历不到，存档里该 auId 缺失（非 false）→ 下次读回 `==nil` 又当默认勾选。
- **后果**: ① 取消勾选存不下来 ② DataMgr 内部表被污染，波及红点/批量按钮可用判断等全局调用方
- **修复**: else 改复制循环（和 if 分支风格一致），复用 L49 已建的空表
  ```lua
  else
      for _, info in pairs(self._needAuctionItemList) do
          self._chooseItemData[info.auId] = info
      end
  end
  ```
- **同源**: 联盟拍卖 `UnionBatchAuction.lua` 一字不差（L52），DataMgr 也返回引用。联盟批量竞价 s1~s9+s1001 全中招。联盟另两个差异：星石计价本就一致（无此 bug）；跨页漏拍结构同（2页签版）。

### Bug2：存档 key 失效（recvTime 是动态当前时间）

- **根因**: 存档 key 含 `getRecvTime()`，而 `_recvTime = SERVER_TIME.getCurrServerTime()`（[DataMgr L20-23](../../Assets/StreamingAssets/script/s9/panel/championAuction/championAuctionDataMgr.lua#L20-L23)），**每次打开主面板（s_req 触发 c_req_cham_auc_info_begin）都变** → key 每次变 → 永远读不回上次记录 → 每次走 else 别名分支（让 Bug1 高频触发，不是偶发）。
- **对比联盟**: 联盟用 `getNextAucTime()`（服务端下发，本期固定），key 同期内稳定。冠军当初「用 getRecvTime 替代 getNextAucTime」是错的——把「固定期次」换成了「动态当前时间」。
- **修复**: DataMgr 新增 `getCurAuctionStartTime()`（本期竞拍开始时间戳，同一期内固定、跨周变化），存档 key 改用它。抽 `getSaveId(self)` 让 load/save 共用，避免两处各 format 不一致。
  ```lua
  local function getSaveId(self)
      return string.format("champion_auction_batch_item_list%s%s",
          self:getMgr():getCurAuctionStartTime(), DATA_CENTER.getUserId())
  end
  ```
- **附带**: fileName `AUCTION_BATCH_ITEM`→`CHAMPION_AUCTION_BATCH_ITEM`、前缀加 `champion_`，与联盟彻底隔离（原设计两系统挤在同一存档文件、同前缀，只靠时间戳区分，理论可碰撞）。
- **坑**: SAVE_DATA 机制 = `saveKey(fileName, key, value)`，fileName 当文件、key 当文件内子键。load/save 的 id 必须同源。

### Bug3：n75 PAGE 枚举偏移（s8 主面板，方案已定）

- **现象**: n75 三分类（全部/竞拍/流拍）点「竞拍」显示全部、点「流拍」显示竞拍内容，整体错位一格。
- **根因**: 冠军拍卖 `PAGE={PREPARE=1,AUCTION=2,BUY=3,SHOW=4}`，但联盟是 `{AUCTION=1,BUY=2}`。n75 绑定照搬联盟 `selectPage(idx-1)`（传 0/1/2），冠军里 1=PREPARE、2=AUCTION，对不上。且 `initComBox` 的 `setSelectedIndex(PAGE.BUY=3)` 越界（n75 只有 0~2）。
- **关键发现**: `PAGE.PREPARE`/`PAGE.SHOW` **全局零引用**（grep 确认），是死代码——PAGE（UI页面）只需 AUCTION/BUY，PREPARE/SHOW 是误抄 STAGE 的混淆物。
- **选定方案**: 方案B — 把 PAGE 改回 `{AUCTION=1, BUY=2}`（删 PREPARE/SHOW 死代码），n75 绑定/initComBox 一行不用动（联盟验证过的 idx-1 逻辑自动生效）。**已落地 s7/s8**（PAGE 均已是 `{AUCTION=1, BUY=2}`）。
- **没选**: 方案A（保留 PAGE 四值改 n75 绑定映射），改动点多、保留死代码、和联盟不一致。
- **附带好处**: PAGE 是全局变量（没 local），联盟/冠军各定义一个全局 PAGE 会互相覆盖；改一致后即使覆盖也是同值，消除隐患。

## 可复用模式

### 批量竞价面板数据结构（ChampionBatchAuction）

| 结构 | 类型 | 范围 | 作用 |
|------|------|------|------|
| `_needAuctionItemList` | DataMgr 引用 | 全局拍品 | 数据源（竞拍期 DataMgr 返回内部表引用，**不是副本**） |
| `_listUnionDress/_listPersonalDress/_listGem` | 数组 | 三页签分流 | initData 按 kind 分流：58神兽装扮 / 57+16战报皮肤+名称特效 / 30星石 |
| `_itemList` | 数组 | **当前页签** | updatePanel 按 tab 选一张赋值，驱动 UI 渲染。**不含勾选状态** |
| `_chooseItemData` | `auId→info` 字典 | **全局** | 勾选状态，跨页签不随 tab 变。loadAuctionItemList 构建，勾选框读写 |
| `_count` | 数 | - | 加价次数 |

**_itemList vs _chooseItemData 是两个正交维度**：_itemList=空间维度（当前看哪页），_chooseItemData=状态维度（哪些被勾）。通过 auId 关联。空校验/提交/总价求的是「当前页 ∩ 已勾选」，必须交叉查，单独看哪个都不对。

### 计价公式（冠军拍卖，星石不翻倍）

```lua
-- basePrice
basePrice = DATA_CHAMPION_AUCTION.getMultiplePriceByItemId(itemType)
if 非星石 then basePrice = basePrice * info.itemCnt end   -- 星石不 *itemCnt（itemCnt通常1）
-- 星石有技能【不翻倍】（需求，Batch/Buy/Oper 三处一致，翻倍代码全注释）
-- addPrice / 提交价
addPrice = basePrice * count * DATA_CHAMPION_AUCTION.getAddPriceRate()  -- Const[7]=0.1
提交价 = info.price + addPrice
```
注意：Oper/Buy 的 basePrice 对星石也 `*itemCnt`（L85/L45 对所有物品先乘），Batch 星石分支不乘；星石 itemCnt=1 时不显现。HasSkill 判断不一致（已知显示 bug）：Oper/Buy 用 `table.size(gem.skillTbl)>0`，Batch itemRenderer 用 `jewel.skillTbl`（真值）；而 `transGemInfoByItemInfo` 无技能时返回空表 `{}`（核实 [weaponLibrary.lua:1492](../../Assets/StreamingAssets/script/s9/panel/weapon/weaponLibrary.lua#L1492) `... or {}`），故 Batch 无技能星石 HasSkill 会被置 1 误显技能槽（仅显示层，技能名因 itemRenderer 内 `if skillType` 保护不会错填）。

### 时间计算收归 DataMgr（消除主面板重复）

主面板原 `getTimeInWeek`/`getAuctionEndTime`/`getStageStartTime` 收归 DataMgr（用户实际命名 `getEndTime`）。主面板改薄包装 `return getMgr():getXxx()`，调用点不动。依赖：SERVER_TIME + getStageRTLeftTime + getStatusTimeTbl（Const[15]）。
```lua
getEndTime()           -- 本期周日24:00，期内固定
getStageStartTime(s)   -- 任意阶段开始时间戳
getCurAuctionStartTime() = getStageStartTime(STAGE.AUCTION)  -- 批量竞价存档key用
```

## 注意事项

- **DataMgr getNeedAuctionItemList 竞拍期返回内部表引用**（非副本）——任何面板拿到后若直接别名赋值再写 nil，会污染 DataMgr。需复制就显式遍历复制。
- **存档 key 的期次标识必须本期固定**，不能用 `SERVER_TIME.getCurrServerTime()`（每次变）。联盟用 getNextAucTime（固定），冠军改用 getCurAuctionStartTime。
- **_count 在 initData(hook) 时重置为1**（L110）：竞拍期别人出价触发 OnChampionAuctionItemDataChanged→initData→玩家调好的加价次数被清回。这是当前客观行为（非 bug），是否调整属策划决策。
- **AI 审查易把联盟逻辑套到冠军**：自动竞价、星石翻倍、跨页提交都被误报过。核实时先确认「冠军 vs 联盟差异表」+「策划需求」，别只看联盟怎么写。

## 关联文件

| 角色 | 路径 |
|------|------|
| 批量竞价面板 | `s9/panel/championAuction/ChampionBatchAuction.lua` |
| 出价/买断弹窗 | `s9/panel/championAuction/ChampionAuctionOper.lua` / `ChampionAuctionBuy.lua` |
| DataMgr | `s9/panel/championAuction/championAuctionDataMgr.lua` |
| 主面板(n75) | `s8/panel/championAuction/ChampionAuction.lua` |
| 联盟同源(对照) | `s9/panel/union/UnionBatchAuction.lua` / `unionAuctionDataMgr.lua` |
| 存档机制 | `base/module/data/saveData.lua` (saveKey/readKey: fileName当文件、key当子键) |

## 已知同源问题（非本次范围，仅记录）

- 联盟批量竞价 `UnionBatchAuction.lua` 存在与本次相同的别名污染（L52 一字不差），覆盖 s1~s9+s1001；本次仅核实 s9，其余赛季未核对，是否修复属项目决策。
