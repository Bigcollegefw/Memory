---
project: cultivation_guide
seasons: s1~s9, s1001 通用（各赛季面板文件一致，同步改动行号相同）
---

# 培养指引 CULT_GUIDE (CultivationGuide)

打资源地时弹出的养成推荐弹窗：左侧推荐项列表(GuideBG>GuideList) + 右侧跳转按钮列表(JumpBG>JumpList)。

## 核心文件
| 角色 | 路径 | 说明 |
|------|------|------|
| 配表 | `autocode/CultivateGuide.lua` | Cultivates + Jumps 两个 sheet，全赛季共用 |
| 面板 | `s*/panel/cultivation/CultivationGuide.lua` | 各赛季文件一致；`getCultivateTbl`/`getJumpById` 在配表文件尾部（autogen 区外） |

## 表结构

### Cultivates（左侧推荐项，现 4 行）
| 字段 | 含义 |
|------|------|
| CultivatesName / CultivateDes | 标题/说明语言 id |
| JumpList | 引用 Jumps 行号的数组（如 {1} / {2,3} / {7,8,9}）；**不写该行永不显示对应跳转** |
| ModuleType | 左侧项门槛，nil 不判断 |
| RecommendField | RecommendHeroLevel / SkillLevel / WeaponLevel / Troops；FIELD_CONF.getValue 算玩家实际值与 npcConf 推荐值比对，驱动默认选中 |

行 k==3（阵容进阶）特殊：不配 JumpList，代码动态组装（单一兵种插 11(步)/12(弓)，再 4、10、13(resLevel≥6)）。

### Jumps（右侧跳转按钮）
| 字段 | 含义 |
|------|------|
| JumpsDes | 按钮文案语言 id |
| Jump | `{cidx=, params=}` 静态跳转；运行时才能确定的行（10 主公详情、13 首占榜）**不配，代码动态填** |
| ModuleType | 解锁门槛；nil=出现即可点 |

## 渲染与点击链路
```
updateRecommendList（左列表，过滤 ModuleType）
  └ item TouchUp → 组 jumpList（配置 JumpList 或 k==3 动态）
      └ updateJumpList(k, jumpList, relativeHero)
          ├ getJumpById(jConfId) 逐个查表 → conf{id, unlocked, JumpsDes, Jump}
          ├ unlocked = (not ModuleType) or FUNCLIB.isModuleUnlock(ModuleType)
          ├ 运行时特例: jConfId==10 动态填 HERO_DETAIL+找主公；jConfId==13 动态填 OPEN_PANEL+RANK/resLevel
          ├ 排序: k~=3 才 sortByKey(unlocked trueFirst, id)；k==3 保持插入顺序
          └ 渲染: isUnlocked / inJump(有无Jump) 控制器 + title 文案
              └ 点击: close + PANEL.tryClose("CHOOSE_TROOP")
                  ├ HERO_JUMP_CIDX(cidx 20/21): JUMP_LIB.jump(cidx, relativeHero) ← params 丢弃
                  └ 其他: JUMP_LIB.jump(cidx, unpack(params)) → 见 project_jump_lib
```
未解锁（有 Jump 但 ModuleType 未达标）：排到列表末尾 + 点击弹 36465 提示。

## 弹出场景（都传 resLevel，行为一致）
- `doTodayConfirm(resLevel, forceList, confirmFunc)` — 战前确认（isPreWar=true），支持"今日不再提示"（USER_CUSTOM_DATA.saveCultNoShowLevTs）
- `show(resLevel, forceList)` — 战后展示，每天每等级一次（checkIsShowByLvAndDay，SAVE_DATA）

## 相关会话
- [cultivation_guide_2026-08-20_occ_rank_jump.md](../sessions/cultivation_guide_2026-08-20_occ_rank_jump.md) — 阵容进阶 tab 新增 Jumps[13] 首占榜跳转 + JUMP_LIB 机制全景（全赛季）
