---
project: union_auction
date: 2026-11-13
seasons: "s1, s3, s5~s10, s1001 (s2/s4 无入口死代码)"
description: 联盟拍卖 ComUnlist 弹窗改版——未上架道具三列 + 本期竞得物品双 tab 整合，零新增协议，竞得从拍卖列表字段筛选
related_projects:
  - project_champion_auction
  - project_union
---

# 联盟拍卖 ComUnlist 双 tab 弹窗 (s1, s3, s5~s10, s1001) - 未上架+竞得物品整合

## 本次任务
UnionAuction 包 `ComUnlist`（主面板 `AuctionNew` 的 `btnUnlist` 入口）从"仅未上架道具"改版为双 tab：未上架道具（橙星石/紫星石/星石宝箱三列）+ 本期竞得物品（行式列表），渲染层整体适配新 FGUI 结构。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 重写 | `s{1,3,5,6,7,8,9,10,1001}/panel/union/UnionAuctionComUnlist.lua` | 双 tab 结构、三列虚拟列表、竞得筛选与渲染 |
| 未动 | `s2/s4/panel/union/UnionAuctionComUnlist.lua` | 旧版死代码（全季无 `UNION_AUCTION_COMUNLIST` 引用、主面板无 btnUnlist），保持原样 |
| 同步 | `D:/y11/client/branch/script_branches/2026_11_11/...` | 分支目录已核验 9 季与主目录一致 |

## 关键决策

### 竞得物品数据不加新协议
- **选了**: 从 `UNION_AUCTION_DATA_MGR:getAuctionList()` 现有数据筛：`curUserId == 我的userId && ( (buyType==AUCTION 且非 checkIsDelaySold) || buyType==BUY )`
- **原因**: `buyType` 是服务端**落锤标记**（非出价时置位，证据=主面板流拍期渲染 SellOut/extend 的分支逻辑），竞拍期/延拍结束置 AUCTION、买断成功即时置 BUY，与"进背包"语义一一对齐；策划确认只显示本期
- **没选**: 仿跨服加 `s_req_user_get_auc_info` 协议——那对协议是跨服**赠送机制的遗留**（Act1114ItemCheck.lua L111 注释"赠送已取消"），联盟无赠送需求；跨期查询需求也被策划否定（本期公示期结束数据清空可接受）

### 渲染照 Act1114ItemCheck 移植 + 三处联盟差异
- extraInfo **老格式**（数字下标数组），跳过跨服的 `transGemExtraNumList` 新格式转换，直接 `COMMON_FUNC.unserialize` 后当 `extraNumList` 用
- 星石属性进度条节点名 `n38/n40`（跨服行组件叫 `progress1/progress2`），已抽 `GEM_PROGRESS_NAME` 表
- 联盟版行组件多 `IsUnion` 控制器（`unionId == getUserUnionId()` 判定）

### 未上架三列的实现
`comListOrange/comListPurple/comListBox`（均为 `ComListItem` 实例，各带 `Type`[橙,紫,箱]+`HasItem` 控制器）各挂一个虚拟列表：`setLayout(FlowHorizontal) + setColumnCount(3) + virtualize(ctx, {defaultUrl=UnionAuction/ComItem})`，ctx 携带列名区分数据源（`virtualize` 的 owner 参数可传自定义 table，renderer 签名 `func(ctx, idx, item)`）。

### tip 弹窗缩放补偿（真·根因修复）
- **选了**: `setComItemInfo` 传 `popComSx = comItemWrap:getScaleX(), popComSy = comItemWrap:getScaleY()`（编辑器里该实例缩放 0.7）
- **原因**: `uifunclib.createPopComPanel` 落点公式 `h = tarCom:getHeight() × sy`（offY=h，弹窗顶=锚点顶+h）**不感知祖先缩放**，而 `localToGlobal` 感知——图标视觉高 106×0.7≈74，按 106 算多掉 ~32px/水平偏 ~16px。`popComSx/popComSy` 经 setComItemInfo（L305-306）透传为 args.sx/sy，先例 `BlackKillRank.lua:92`
- **没选**: 挪 FGUI 图标位置（破坏行排版）/ `popComSy=92/106` 魔数（治错病的产物，已撤）
- **对照组**（根因证据）: 主面板 ComAuctionItemNew 的锚点 `item`（n0_hq6n，106×106 直挂行内，**无缩放祖先**）走同一工厂表现正常——同公式、无缩放链即无误差；ComItemBought 锚点是缩放 0.7 的 comItemWrap(n39_hbmx) 的内层 Common/Item(n0_j89a，自身 scale=1)。**位置基准对**（localToGlobal 含缩放）+ **尺寸估算错**（不含祖先缩放）→ 表现为"整体平移一段"而非漂移
- **数值对账**（验证法）: Unity 量测实测偏差 Δ=(偏右15, 偏低36) vs 公式预测 Δ=(偏右15.9, 偏低31.8)——offX 误差=(106−74.2)/2≈16、offY 误差=106−74.2≈32，X 轴精确吻合即定案；量测目标值本人标注"不准确仅供参考"，Y 差 4px 在目测误差内
- **连带发现**: createPopComPanel 的 sy 兜底写成 `args.sy or tarCom:getScaleX()`（uifunclib ~L3326，应为 getScaleY）——等比缩放下无害，未来遇非等比缩放锚点会算错 h

## 可复用模式

**竞得判定**（本期已结算且得主是自己）：
```lua
info.curUserId == DATA_CENTER.getUserId()
and ( (info.buyType == COMMON_CONST.UNION_AUCTION_BUY_TYPE.AUCTION and not dataMgr:checkIsDelaySold(info))
   or info.buyType == COMMON_CONST.UNION_AUCTION_BUY_TYPE.BUY )
```

**多列虚拟列表共享 panel**（ctx 区分数据源）：
```lua
list:virtualize({ panel = self, comName = "comListOrange" }, {
    defaultUrl = PACKAGE.getItemUrl("UnionAuction", "ComItem"),
    itemRenderer = renderCell,   -- function(ctx, idx, item) 读 ctx.panel._colDataMap[ctx.comName]
})
```

**isGemSkill 显示特技名的前提**：`setComItemInfo` 传 `isGemSkill=true` 会走 uifunclib 的 `lv = argsList[GEM_SKILL1_LEV_IDX]`（L366）拼等级，数组缺该槽即 nil 比较崩溃——联盟拍卖 extraInfo 老格式只序列化到 [10]（SKILL1_KEY=9/VAL=10），须先补 `extraNumList[GEM_SKILL1_LEV_IDX] = ... or 0`（=0 时显示纯技能名不带等级）。

**FGUI↔Unity 坐标语义事实表**（C# 源码验证，谈落点/缩放类问题先查这里）：

| 概念 | 事实 | 依据 |
|---|---|---|
| GObject.x/y | **永远是父坐标系左上角，与 pivot 无关**——`setPivot(0.5,0.5)` 不改 x/y 含义，只改旋转/缩放锚心 | GObject.cs `HandlePositionChanged` L1978-1991：!pivotAsAnchor 时 `xv += width×pivotX`，经 displayObject 的 pivotOffset 抵消，净效果 gameObject 原点=左上角 |
| Unity Inspector | Transform Position = (GObject.x, **−**GObject.y)（Y 镜像）；Scale = 自身 scale **非累积** | 实测对账 (143,−314)≡FairyGUI(143,314)；**DisplayObjectInfo 的 Position 字段就是 GObject.x/y**，调试直接读它 |
| getWidth/getHeight | 逻辑尺寸，**不含任何缩放**；屏上实际 = size × 自身scale × 祖先scale链 | 手动 `size×scale` 补偿的代码天然只能补自身一层——正是本次 bug 模式 |
| localToGlobal / globalToLocal | 走 `cachedTransform.TransformPoint` / 逆变换，**全部祖先的位移+缩放自动叠加** | 与 herosample_2026-07-06 skill_tips_y_drift 会话的验证一致 |

**createPopComPanel 运行机制**（uifunclib ~L3267）：`createFreNowTimer(fn, 0)` **每帧重定位**——列表滚动弹窗跟随锚点、`tarCom` 失效(isValid=false)自动关闭；全屏透明 mask(`drawRect Color.clear`) 点击关闭；落点公式 offX=−(panelW−w)/2 水平居中 + 四向越屏钳制（优先级 下>上>右>左，下方不够翻上方、再不够贴底）；弹出的组件 `setPivot(0.5,0.5)` 不影响 setXY 语义（见上表）。

## 注意事项
- **跨赛季 API 差异三连坑**（均在 s6 炸过）：①`getNowAuctionList` 仅 s1/s1001 的 dataMgr 有 → 全季通用 `getAuctionList()`（PREPARE 期返回下期列表但无已结算数据，筛出必空）；②WEAPON_LIB 只有 `registerRichTextLink`（无 registerRichText，我手误抄漏 Link 扩散过 9 季）；③`COMMON_CONST.GEM_SKILL1_LEV_IDX` 等 GEM_* 常量各季 const.lua 都有（s6 uifunclib 自用在先）
- **层级导出器（.claude/fgui_hierarchy/）不导出 scale 和 pivot**——谈坐标/弹窗落点问题必须先要运行时数值（打印 getScaleX 或看 Inspector），不许假设 scale=1
- **Unity Inspector 数值是世界坐标**，与 FGUI 设计坐标不同——拿到坐标先确认坐标系再推理（本次 y=-300 被误读成 FGUI 负坐标，推出整套错误的"虚拟列表回收"理论并错误移除过实时刷新 hook，后由同事回滚）
- 竞得列表保留实时刷新（`OnUnionAuctionItemDataChanged/OnUnionAuctionDataChanged` 两个 hook → updatePanel），落锤/买断推送即时可见
- **同名 ComJewelAttr 有两份**：BuildHeroWaepon 包（`setComItemInfo` isTips 通用路径，联盟拍卖弹的就是它）vs Act1114 包（Act1114.lua `showJewelAttrPop` 跨服专用）——调试时看 Inspector 的 Resource 字段区分归属，按组件名搜会找错调用方；isTips 分支只对 GEMSTONE/RED_GEMSTONE 且 jewelItemData 非空才弹它，否则走 registerItemTouchFunc 普通道具详情
- 根级 `HasItem` 控制器在未上架 tab 恒置 1（根空态图 groupNone 的二级显隐挂了 Type 控制器，强制置 1 防跨 tab 误显示）
- `isCollect`/`s_collect_auction_item` 是**收藏拍品**开关、`c_req_auction_box_rec` 是联盟宝箱记录——都与"竞得/领取"无关，别混

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | `s*/panel/union/UnionAuctionComUnlist.lua` |
| 数据管理器 | `s*/panel/union/unionAuctionDataMgr.lua`（STAGE/访问器/checkIs* 判定族） |
| 主面板入口 | `s*/panel/union/UnionAuctionNew.lua`（btnUnlist → PANEL.create UNION_AUCTION_COMUNLIST） |
| 协议目录 | `s*/common/protocol/union/`（.pto 文件族）+ `tbl/auction_info.tbl` |
| 渲染参照 | `s*/panel/activity/act1114/Act1114ItemCheck.lua`（跨服竞得弹窗，PANEL_WINDOW 同款） |
| 弹窗定位 | `s*/module/uifunclib.lua` 的 `createPopComPanel`（~L3267）+ setComItemInfo isTips 分支（~L298） |
| FGUI 层级 | `.claude/fgui_hierarchy/UnionAuction.md`（ComUnlist `hudbxdq`/ComItemBought `hbmxxew`/ComItem `j89axe1`） |
| 坐标语义源码 | `Assets/FairyGUI/Scripts/UI/GObject.cs` L1978-1991（HandlePositionChanged，pivot 与 x/y 关系的定案依据） |

## 已知问题
- s2/s4 的 UnionAuctionComUnlist.lua 为旧结构（conListItem 单列表），在现 FGUI 包下不可运行，因无任何打开入口而成死代码；若未来 s2/s4 启用该功能需整体同步
- FGUI 包为全季共享（非每季一份），改 UnionAuction 包组件影响所有引用它的赛季
