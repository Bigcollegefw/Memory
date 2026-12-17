---
project: union_auction
seasons: s1~s10 + s1001 (弹窗功能 s1, s3, s5~s10, s1001; s2/s4 无入口)
description: 联盟拍卖 UnionAuction — 协议族、auction_info 字段语义、竞得判定、ComUnlist 双 tab 弹窗、DataMgr 跨季差异
related_projects:
  - project_champion_auction
  - project_union
---

# 联盟拍卖 UnionAuction

联盟拍卖（非跨服）。跨服版本见 [project_champion_auction.md](project_champion_auction.md)（UI 复用同一 FGUI 包，协议/数据表独立）。

## 核心文件
| 角色 | 路径 |
|------|------|
| 主面板 | `s*/panel/union/UnionAuctionNew.lua`（组件 AuctionNew，btnUnlist 开弹窗） |
| 道具查看弹窗 | `s*/panel/union/UnionAuctionComUnlist.lua`（组件 ComUnlist，双 tab） |
| 出价/买断/批量 | `UnionAuctionOper.lua` / `UnionAuctionBuy.lua` / `UnionAuctionBuyConfirm.lua` / `UnionBatchAuction.lua` |
| DataMgr | `s*/panel/union/unionAuctionDataMgr.lua` |
| 数据表 | `autocode/UnionAuction.lua`（DATA_UNION_AUCTION 前缀取值） |
| 协议 | `s*/common/protocol/union/`（auc/auction 族 .pto） |

## 协议族（union/ 目录）
| 协议 | 方向 | 用途 |
|------|------|------|
| `s_req_auction_info` → `c_req_auction_info_begin/_info/_end` | 拉 | 拍卖主数据（begin 带 curStage/stageLeftTime/goldCnt/nextAucTime 4 参，跨服只有 2 参） |
| `c_sync_auction_item` | 推 | 单品更新（出价/落锤/买断） |
| `s_req_auc_unsale_info` → `c_req_auc_unsale_info_begin/_info/_end` | 拉 | 未上架道具（三段式，_info 多批累加） |
| `s_add_auction_item_price` / `s_buy_auction_item` | 发 | 出价 / 买断 |
| `s_collect_auction_item(auId, state)` | 发 | **收藏拍品**开关（≠领取竞得物） |
| `s_set_auto_add_auc_price` / `s_cancel_auto_add_auc_price` | 发 | 自动竞价（跨服无） |
| `s_req_auction_lock_time` / `s_stop_look_auction` / `s_req_auction_red_point` / `s_read_auction_red_point` / `c_sync_auction_red_point` | - | 锁定时间/停止查看/红点族 |
| `c_req_auction_box_rec`（unionGift 目录） | 拉 | 联盟宝箱开启记录（UnionBoxTip 用，与竞得无关） |

**跨服独有**: `s_req_user_get_auc_info`/`c_req_user_get_auc_info`（竞得物品账本，赠送机制遗留）。联盟**没有**也不需要——竞得从拍卖列表字段筛（见下）。

## auction_info 字段语义（tbl/auction_info.tbl）
`auId/itemType/curUserId/userName/price/itemCnt/extraInfo/leftTime/buyType/isCollect/selfPrice/unionId/simName/autoAddPrice`

- **buyType = 服务端落锤标记**：未成交 -1；竞拍成交（竞拍期或延拍结束时置）=AUCTION(1)；买断成交（即时）=BUY(2)。出价期间不置位
- **curUserId**：当前最高价/最终得主（NO_USER_ID="-1"）
- **selfPrice**：我的出价；`selfPrice>0 && selfPrice<price && curUserId≠我` = 被超价（`_needAuctionItemList` 批量竞价场景）
- **leftTime>0**（checkIsDelaySold）= 延拍倒计时中，未落锤
- **extraInfo**：星石序列化**老格式**数字下标数组（[1]=品质…[9]=SKILL1_KEY、[10]=SKILL1_VAL；**无 [11]=SKILL1_LEV**——跨服是新格式经 transGemExtraNumList 转换后会补齐）

## 竞得判定（已验证）
```lua
info.curUserId == DATA_CENTER.getUserId()
and ( (info.buyType == COMMON_CONST.UNION_AUCTION_BUY_TYPE.AUCTION and not dataMgr:checkIsDelaySold(info))
   or info.buyType == COMMON_CONST.UNION_AUCTION_BUY_TYPE.BUY )
```
数据生命周期=本期（PREPARE 期列表清空换下期，历史竞得不可查，策划已确认接受）。

## DataMgr 访问器跨季差异（重要）
| 访问器 | 存在范围 |
|--------|----------|
| `getAuctionList()` | **11 季全有**（PREPARE 返 `_waitAuctionList`，其余返 `_auctionList`）——跨季代码用这个 |
| `getNowAuctionList()` / `getwaitAuctionList()` | **仅 s1/s1001** |
| `checkIsDelaySold` / `checkIsSoldInAuctionStage` / `checkIsSoldInBuyStage` / `isSrvInited` / `reqData` | 11 季全有 |
| Hook `OnUnionAuctionItemDataChanged` / `OnUnionAuctionDataChanged` | 11 季全有（dataMgr doHook + 各面板注册） |

## ComUnlist 弹窗结构（FGUI `hudbxdq`，UnionAuction 包）
- 根控制器 `Type`[未上架道具,竞得物品]（tab 切换）/ `HasItem`[无,有]（竞得 tab 空态，未上架 tab 恒置 1）
- `btnTabUnlist`/`btnTabBought`（各带 comRedPoint）→ selectTab
- 未上架页：三列 `comListOrange/comListPurple/comListBox`（ComListItem 实例，各带 `Type`[橙,紫,箱] 标题 + `HasItem` 列内空态），列内 `list` 虚拟化 FlowHorizontal×3 列，项=ComItem(106x106)
- 竞得页：表头 groupItemTitle + `listItemBought`，行=ComItemBought(1018x92，`Type`[星石,非星石]/txtPrice/n38/n40 进度条/txtSkill/IsUnion)
- 行项组件对比：ComAuctionItemNew（主面板，item@y=-7 无缩放）vs ComItemBought（comItem@y=+7 **带 0.7 缩放**——tip 弹窗须传 popComSx/popComSy）

## 弹窗锚点机制（uifunclib.createPopComPanel，跨模块通用）
落点 = 锚点格子**视觉底边正下方**、水平居中、越屏翻转/贴边，每帧跟随锚点。公式 `h = getHeight()×sy` **不感知祖先缩放**而 `localToGlobal` 感知 → 锚点链上有缩放时必须把真实缩放经 `popComSx/popComSy` 传进 setComItemInfo（先例 BlackKillRank.lua:92）。sy 兜底笔误写成 `getScaleX()`（等比无害，非等比锚点会错 h）。坐标语义定案：GObject.x/y 恒为左上角与 pivot 无关（GObject.cs:1978-1991）、Inspector Transform=(x,−y) 镜像且 DisplayObjectInfo 的 Position 字段即 GObject.x/y、getWidth 不含任何缩放——完整事实表见 session。

## 注意事项
- FGUI 层级导出器**不导出 scale/pivot**——坐标类问题先取运行时数值；Unity Inspector 是世界坐标，≠ FGUI 设计坐标
- `isGemSkill=true` 显示特技名前必须补 `extraNumList[GEM_SKILL1_LEV_IDX] or 0`（联盟老格式缺 [11] 槽，nil 比较崩溃）
- WEAPON_LIB 全季只有 `registerRichTextLink`（不存在 registerRichText）
- s2/s4 弹窗无入口（主面板无 btnUnlist、全季无 PANEL.create 引用），其旧文件为死代码
- 同名 ComJewelAttr 有两份：BuildHeroWaepon 包（联盟/通用 isTips 路径）与 Act1114 包（跨服 showJewelAttrPop），按 Inspector Resource 字段区分

## 相关会话
- [union_auction_2026-11-13_comunlist_bought_tab.md](../sessions/union_auction_2026-11-13_comunlist_bought_tab.md) — ComUnlist 双 tab 改版全记录：协议选型(零新增)/竞得判定/三列虚拟列表/Act1114 移植差异/缩放根因/跨季 API 三坑
