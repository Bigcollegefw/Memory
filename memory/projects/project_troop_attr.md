---
project: troop_attr
description: 编队属性"账本" getAttrInfoTbl 的返回表语义与 flags、属性预览弹窗 TROOP_BUFF(ComBuffDetail) 的行渲染与 isWuChao 分叉、带兵口径；主编队/乌巢/GVG/竞技场共用
created: 2026-12-15
---

# 编队属性账本 getAttrInfoTbl + 属性预览 TroopBuff (全赛季通用)

> 主编队 TroopEdit、乌巢 WuChaoTroopEdit、GVG GVGFormation、竞技场/驻防等编队页共用同一套公式。L2 通用经验，具体页面见相关 session。

## getAttrInfoTbl 是什么
位置 [s5/module/troop/troopEditLibrary.lua:150](Assets/StreamingAssets/script/s5/module/troop/troopEditLibrary.lua#L150)。**不算最终值**，把加成按「属性 × 来源」拆开记账，页面自己套公式：

```
最终属性 = base × multi × (1 + addRate) + add
  base  = Σ attrBaseTbl      multi = Π attrMultiRateTbl
  addRate = Σ attrAddRateTbl  add = Σ attrAddTbl
```

| 返回表 | 记什么 | 例 |
|---|---|---|
| `attrBaseTbl[属性]` | 兵种配置裸值（攻/防/血/攻城/移速/射程）+ 带兵基数 | 攻击 25.5 |
| `attrAddRateTbl[属性][来源]` | 百分比加成 | 攻击·科技 = 0.70 |
| `attrAddTbl[属性][来源]` | 固定值加成 | 带兵·等级 |
| `heroAttrAddRateTbl / heroAttrAddTbl` | 同上，**按武将各记一笔**（主将/副将位），供展开子行 | 诸葛亮·专武 = 0.10 |
| `attrMultiRateTbl` | 乘算项，只有 `DMG[SOLDIER_CNT] = √兵力` | — |
| 第 7 个返回 `belongTbl` | 阵营→人数（面板拿去算羁绊） | 蜀=3 |

`ATTR_TYPE`：ATK=1 DEF=2 HP=3 DMG(攻城)=4 SPEED=5 SCNT(带兵)=6 ATK_DIS=7。`ATTR_SRC_TYPE`（18 种）分两类：**武将自带**（`HERO_SRC_TYPE`：SKILL/STAR/TALENT/WEAPON/LEVEL → 按武将拆）和**全局**（SOLDIER 兵种等级/TECH/CITY 联盟城池/UNION_TECH/BELONG 羁绊/AFFAIR 内政/AREA_SKIN 主城皮肤/MARCH_EFF 行军特效）。

**各来源的数据来源**（全是客户端本地：配置表 + 玩家数据，服务端不下发编队属性）：
- 等级带兵：`heroInfo.grade × DATA_HERO_UP.getConst(6)`（=100/级）。`grade` 是**武将等级**（`convertSrvHeroInfo` 里 oldLevel/newLevel 就是它），不是品阶/星级；`star` 才是星级（≤5）
- 星级：`DATA_HERO_BASE.getStarEffectByTypeAndStar` 累加（STAR_CONF hp/att/def 百分比）
- 技能：只认 `IMLTYPE_CONF` 里的 `ATT_RANGE`（弓兵射程），**技能对攻防加成恒为 0**（战斗技能 imlType 如 1003/6021 不在表里）
- 天赋：`DATA_HERO_TALENT` 的 Effect → `TALENT_EFFECT_TO_ATTR`，`ExtraValue.tarTalentEff[兵种]` 可按兵种换效果
- 专武：宝石 `weaponGemTbl`（`WEAPON_EFFECT` 表 + `isAdaptSKind` 兵种适性）+ **锻造属性 `weaponFirmAttrTbl`**（需 `grade ≥ Const[2566]=30`，`value = v/10000`，`DATA_HERO_WEAPON_ATTR.getWeaponAttrInfo(k)` 定属性类型，如 9001=ForceAttDefAdd「全兵种攻防加成(橙将)」、9002=紫将）
- 羁绊：Const[3060] 同阵营 2 人 2%、3 人 5%
- 兵种等级：`useSoldierMaxLvAdd` ? `calMaxLevelSoldierAddAttr`（BuildingUpgrade 表最高级 Bonus）: `calMaxCurLevelSoldierAddAttr`（玩家当前军营等级）
- 科技/联盟科技：`getSoldierAttrTechEffByKind(兵种, {useMaxLv})` → 满级总和 或 玩家当前
- 内政 `AFFAIR_LIB.getAffairBonus(兵种对应的任命建筑)`；城池 `UNION_CITY_DATA_MGR:getCitySoldierAttrAdd()`；装扮 `DRESSUP_LIB.getAreaSkinSoldierBuff / getMarchEffSoldierBuff(tpos)`

**flags = 把某些来源的账划掉**：`isFakeTroop`（武将数据改读 `params.heroInfoList` 而非 DATA_CENTER）、`heroInfoList`、`troopBaseSCnt`（覆盖带兵基数，不传读 `getTroopBaseSCnt()` 主城军营）、`noCityAdd`、`noAffair`、`noDressBuff`（同时关皮肤和行军特效）、`useSoldierMaxLvAdd`、`techUseMaxLv`、`weaponContext.noSeason`。**`noSeason` 没被函数读取**，传了无效。

## 属性预览弹窗 TROOP_BUFF（Common/ComBuffDetail）
[s5/panel/troop/TroopBuff.lua](Assets/StreamingAssets/script/s5/panel/troop/TroopBuff.lua)，`PANEL.create(nil, "TROOP_BUFF", proxyObj)`。四栏 comSCnt/comAtk/comDef/comHp，每栏：标题 `基础值(基数+加成)`、列表 `n150`（"总计加成"行 + 全局来源行 + 每武将一行 `isHero=1` 带展开箭头 `n139`，展开用 ComBuffListHeroDetail 列该武将各来源）。

**proxy 契约**：`getAttrInfoTbl()`（6 个返回值）、`getHeroType(fpos)`、`getPos()`、`getName()`、可选 `getIsWuChaoProxy()`。`proxyObjName` 是未定义全局（恒 nil），`getName()` 非空即可。

**`isWuChao` 分叉**（名字叫乌巢，语义是"假部队"）：
| | isWuChao=true | false |
|---|---|---|
| 来源清单 | 不含 AFFAIR | 含 AFFAIR，总计也剔掉 AFFAIR |
| 总计 | 只累加**全局来源**（武将行单列，所以总计 ≠ 实际总加成） | 含武将 |
| 兵力明细 | 基础带兵行 `attrBaseTbl[SCNT]` + 等级 | 还读 `BTYPE_AREA_ARMY` 军营等级做主城拆解 |
| 武将行 | `isHero=0` | `isHero=1` |

乌巢 proxy 与 GVG proxy 都返回 true。武将行只在 `totalValue > 0` 时创建（TroopBuff.lua:310），所以"没有武将行"= 该账号这几个将的星级/天赋/专武加成为 0。

## 带兵口径
- 主编队：基数 = `getTroopBaseSCnt()`（Const[1022] 初始值 + 军事府等级），每将 +`grade×100`
- 乌巢：`将数 × Act1013 Const[57]`=5000，与等级无关；proxy 末尾**覆写汇总账** `attrAddTbl[SCNT][LEVEL] = getMaxSoldierCnt()`。恰好自洽是因为服务端快照固定 `grade=50`（50×100=5000）
- GVG：`将数 × GVG Const[18]`=8000（同款覆写汇总账）。但按武将拆分表没被覆写，每将行显示 `grade×100`（真实等级），与总计口径不同
- 面板右侧兵力：`txtTroopsNow` / `txtTroopsSoldierMax` = proxy `getMaxSoldierCnt()`

## 乌巢武将快照（为什么乌巢的数值"全满"）
进乌巢编队页发 `s_req_wuchao_troop`（3 队）+ `s_req_wuchao_herolist`（全部武将）。服务端固定下发：`grade=50`、`skillInfo` 全 10 级、`star=0`、`weaponFirmAttrTbl={k=9001,v=1000}`（橙将，全兵种攻防 **+10%**；紫将 9002 v=500 → +5%）、四维 attrInfo 数值极大。客户端收到后（[s5/module/wuchao/mgr.lua:239-255](Assets/StreamingAssets/script/s5/module/wuchao/mgr.lua#L239-L255)）清空 `weaponGemTbl / talentInfo`，**保留** `weaponFirmAttrTbl` 与 `weaponType`。所以乌巢属性预览里：每将 +10% 攻防来自**专武锻造属性**（不是技能）；科技/兵种等级"满"是客户端 flags 读表满级，与账号无关。需求文档 E56：GVG 用玩家真实快照，不套乌巢的固定 50 级。

## 关联文件
| 角色 | 路径 |
|------|------|
| 公式 | s5/module/troop/troopEditLibrary.lua（getAttrInfoTbl:150, ATTR_SRC_TYPE:13, WEAPON_EFFECT:89） |
| 预览弹窗 | s5/panel/troop/TroopBuff.lua |
| 兵种等级/科技加成 | base/module/funclib.lua:2270-2380（calMaxLevelSoldierAddAttr / getSoldierAttrTechEffByKind） |
| 配置 | autocode/Const.lua（[6]… [2566] [2930] [3060]）、autocode/HeroUpgrade.lua Const[6]、autocode/HeroWeaponAttri.lua（9001/9002）、autocode/ActReward/Act1013.lua Const[46]=3 队 [57]=5000、autocode/GVG/GVG_CN_1.lua Const[5]=5 [18]=8000 |

## 相关会话
- [gvg_2026-12-15_formation_settroopsnew.md](../sessions/gvg_2026-12-15_formation_settroopsnew.md) — GVG 编队页迁移；proxy 契约、isWuChao=true 的原因、乌巢快照与 GVG 真实数据的差异
