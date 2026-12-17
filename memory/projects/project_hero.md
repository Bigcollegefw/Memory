---
name: project_hero
description: 英雄营地 HeroCamp 页面架构经验 (s1~s9 + s1001)
type: project
---

# 英雄营地 (s1~s9 + s1001 通用)

## 架构

```
HeroCamp.lua (主Panel, PANEL_FULL_SCREEN)
  ├── logic/heroCamp/my.lua      (TYPE.MY = 1, 自己的英雄)
  ├── logic/heroCamp/reward.lua  (TYPE.REWARD = 2, 奖励预览)
  ├── logic/heroCamp/preview.lua (TYPE.PREVIEW = 3, 预览)
  └── comSubNode 子面板容器 (按 PAGE 切换):
       ├── HeroDetail.lua  (PAGE.DETAIL)
       ├── HeroAttr.lua    (PAGE.ADD_ATTR)
       ├── HeroTalent.lua  (PAGE.TALENT)
       └── HeroSkill.lua   (PAGE.SKILL)
```

- Logic 对象由 `createLogicObj(pType, panel)` 创建，`HeroCamp:switchLogicObj()` 时创建一次
- Logic 对象继承 `PANEL_LOGIC_BASE.clsObj`，不是 Panel（不会自动调 `regBtn`，需 `logicBase.__init__` 手动调）
- 点击英雄头像不重建 logicObj，只是更新 `_heroInfo` + 调用各面板的 `updatePanel()`
- 选择英雄链路: `comHero:setTouchUpFunc()` → `self._selected_heroType = heroType` → `selectHero()` → `updatePanel()` → `switchPage()` → 子面板刷新

## 按钮绑定三层机制

| 层 | 位置 | 机制 | 示例 |
|:--|:--|:--|:--|
| 1 | Logic 对象的 `getBtnConf()` | `logicBase.__init__` 自动调用 `panel:regBtn(self:getBtnConf())` | btnCostume, btnResetAll, btnChoose |
| 2 | Logic 对象的 `init()` 直接 `setTouchUpFunc` | 逻辑复杂需访问局部变量时 | btnShareHero |
| 3 | 主 Panel 方法中直接绑定 | 不依赖 logic 类型的按钮 | btnArray (HeroCamp:updateBaseInfo) |

`getBtnConf()` 只返回纯数据表，不查找按钮。`regBtn()` 消费该表时通过 `getWidgetChild(btnName)` **递归搜索**整个 FGUI 节点树。

## 数据流

### 两层数据源

| | DATA_HERO_BASE | DATA_CENTER |
|:--|:--|:--|
| 是什么 | 静态配置表 | 运行时动态数据 |
| 来源 | `autocode/HeroBase.lua` | 服务器协议下发 |
| 谁有数据 | 所有英雄 | 仅已拥有英雄 |
| 访问方式 | `getHeroInfoByType(heroType)` | `getHeroInfo(heroType)` |

```lua
local function getHeroInfo(self, heroType)
    return DATA_CENTER.getHeroInfo(heroType)           -- 已拥有
           or HERO_DATA_MGR.getHeroDefaultInfo(heroType)  -- 未拥有（构造默认数据）
end
```

### 协议流程
- 登录拉取: `s_req_all_hero` (客户端发) → `c_req_all_hero` (服务端回，含 `hero_base_info[]`)
- 增量推送: `c_sync_hero_base_info` / `c_sync_hero_hurt` / `c_update_hero_weapon` / `c_del_hero_new_tag`
- 数据转换: `convertHeroInfo()` → `convertHeroAttrInfo()` (协议格式→结构化) + `convertHeroSkillInfo()` (数组→map)
- 存储: `dataCenter.lua` 的 `heroData[heroType] = convertedInfo`
- 属性计算: `calHeroAttrValue(attrType, heroType, grade)` → `HeroBase.lua` 取 `base` + `addRate` × `grade`

### 协议命名规则
- `s_` 前缀: 客户端 → 服务端 (client **s**ends)
- `c_` 前缀: 服务端 → 客户端 (server **c**alls back)

## 子面板切换
- `SUB_PANEL_CONF` 映射 PAGE → 子面板名
- `showSubPanel(page, heroInfo)` → `tryCreateSubComPanel("comSubNode", key, heroInfo)`
- `switchPage()` 先调 `showSubPanel()`，再调 `setCameraType()`

## 关键文件

| 角色 | 路径 |
|:--|:--|
| 主 Panel | `s*/panel/hero/HeroCamp.lua` |
| Logic 基类 | `base/module/fairyGUI/panel/logicBase.lua` |
| Logic (我的) | `s*/panel/hero/logic/heroCamp/my.lua` |
| Logic (预览) | `s*/panel/hero/logic/heroCamp/preview.lua` |
| Logic (奖励) | `s*/panel/hero/logic/heroCamp/reward.lua` |
| 子面板-详情 | `s*/panel/hero/HeroDetail.lua` |
| 子面板-加点 | `s*/panel/hero/HeroAttr.lua` |
| 子面板-天赋 | `s*/panel/hero/HeroTalent.lua` |
| 子面板-技能 | `s*/panel/hero/HeroSkill.lua` |
| 数据管理 | `s*/panel/hero/logic/heroDataMgr.lua` |
| 运行时数据 | `s*/module/data/dataCenter.lua` |
| 静态配置 | `autocode/HeroBase.lua` |
| 协议定义 | `s*/common/protocol/hero/` |
| Panel 基类 | `base/module/fairyGUI/panel/base.lua` |
| 全屏 Panel | `base/module/fairyGUI/panel/fullScreenPanel.lua` |

## Panel / Logic 分离模式

全项目 **仅 6 个 Panel 使用此模式**（< 0.7%），其余 ~905 个 Panel 逻辑全在自身。

### 什么时候用
**唯一条件**：同一 UI 容器需要展示多种根本不同的数据/交互（有 `pType` 参数切换）。

### 继承层级
```
clsObject (根)
├─ UI_TEMPLATE → Panel 链 (有 FGUI 节点树)
│   ├─ PANEL_FULL_SCREEN  (338 files)  ← HeroCamp
│   ├─ PANEL_WINDOW        (408 files)
│   ├─ PANEL_POPUP         ( 57 files)
│   └─ PANEL_SUB_COM       (108 files)  ← HeroSkill
│
└─ PANEL_LOGIC_BASE (纯逻辑对象，无 FGUI 节点)
    └─ HERO_LOGIC_BASE
        └─ HeroCampMY / HeroCampPREVIEW / HeroCampREWARD
```

### 设计决策树
- 同一面板壳要支持多种完全不同的业务? → YES → 分离模式
- 只是展示单一内容? → NO → 逻辑全写 Panel 自身（99% 的情况）

### 只读预览怎么实现（HERO_CAMP_PREVIEW，2026-12-15 从乌巢/GVG 编队页点卡梳理）
- 调用：`PANEL_HERO_CAMP.show(TYPE.PREVIEW, panelArgs)`，panelArgs = `{heroType, heroInfo, isShare, clickBlockTips}`。`show`（HeroCamp.lua:615）先找已有 `HERO_CAMP` 面板复用其 3D 场景（新建 `HERO_CAMP_COPY` 叠上去，退出时 `tryGenHeroObj` 换回原武将），没有才 `PANEL_SCENE_BASE.createHeroScene(heroType…)`
- 链路：`HeroCamp:InitFunc(sceneObj, pType, ...)` → `switchLogicObj` → `LOGIC_CONF[TYPE.PREVIEW] = HERO_CAMP_PREVIEW.clsObj:New(panel):init(...)`
- **数据由调用方递进来**：`self._heroInfo = heroInfo or HERO_DATA_MGR.getHeroDefaultInfo(heroType)`，不重新拉；乌巢递的是服务端 50 级快照，所以预览的是"活动内形态"而不是主城真实武将。`isShare=false` 时按快照重算 DPS，`true`（聊天分享卡）用冻结值
- **只读手段**：`Zhaomu=2`、隐藏左侧武将列表与招募条件、隐藏 `LAYER_MAIN_UI`（release 时恢复）；详情/技能页签可看，加点/天赋/加号按钮与遮罩点击 → `TELLME_BASE.normalById(clickBlockTips)`。`clickBlockTips` 默认 36098「武将预览中，无法点击」，由调用方按场景定制（乌巢编队页传 24937「乌巢活动内武将数据固定…」）
- 面板侧保险：`switchPage` 里只要 `logicType ~= TYPE.MY`，进加点和天赋页一律拦

## 相关会话

- [session_hero_2026-06-22_liezhuan.md](../sessions/session_hero_2026-06-22_liezhuan.md) — 新增列传按钮与文本展示
- [session_hero_2026-06-23_panel_logic_pattern.md](../sessions/session_hero_2026-06-23_panel_logic_pattern.md) — Panel/Logic 分离模式全景分析
- [hero_2026-07-14_herolist_sample_sort.md](../sessions/hero_2026-07-14_herolist_sample_sort.md) — HeroList 排序：主公卡提到新武将之后、其他未上阵之前 (s1+s1001)
- [gvg_2026-12-15_formation_settroopsnew.md](../sessions/gvg_2026-12-15_formation_settroopsnew.md) — 编队页点卡打开 HeroCamp 只读预览的完整链路（show 场景复用 / PREVIEW logic 的数据来源与拦截手段 / clickBlockTips 定制）
