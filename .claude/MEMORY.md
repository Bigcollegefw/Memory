# Claude Code Memory Index

## 用户信息（所有对话共享）
- [memory/user_role.md](memory/user_role.md) — 用户角色与偏好

## 协作偏好（所有对话共享）
- [memory/feedback.md](memory/feedback.md) — 反馈与指导原则

## 项目经验（按功能模块，非赛季）

> **跨赛季说明**: 代码从 s1 流向后续赛季，大部分逻辑 s1→s6 通用。赛季号只是入口目录，不代表隔离。搜"排行榜"命中所有赛季的排行榜经验。

### 排行榜 (s4/s5/s6 通用)
- [memory/projects/project_s5_rank.md](memory/projects/project_s5_rank.md) — 通用经验
  <!-- 新 session 挂在下面: [memory/sessions/rank_YYYY-MM-DD_desc.md]() — 一句话 -->

### 英雄属性 (s1~s1001 通用)
- [memory/projects/project_hero_attr.md](memory/projects/project_hero_attr.md) — 通用经验
  - [memory/sessions/hero_attr_2026-07-10_talk_voice_chain.md](memory/sessions/hero_attr_2026-07-10_talk_voice_chain.md) — Talk 字段完整加载链路 + 空字段兼容性

### 烽火台眼 Flag (s1~s6 通用)
- [memory/projects/project_firebeacon_flag.md](memory/projects/project_firebeacon_flag.md) — 通用经验

### 英雄营地 (s1~s9 + s1001 通用)
- [memory/projects/project_hero.md](memory/projects/project_hero.md) — 架构、按钮绑定、数据流、子面板体系
  - [memory/sessions/session_hero_2026-06-22_liezhuan.md](memory/sessions/session_hero_2026-06-22_liezhuan.md) — 新增列传按钮与文本展示
  - [memory/sessions/session_hero_2026-06-23_panel_logic_pattern.md](memory/sessions/session_hero_2026-06-23_panel_logic_pattern.md) — Panel/Logic 分离模式全景分析与设计原则
  - [memory/sessions/hero_2026-07-14_herolist_sample_sort.md](memory/sessions/hero_2026-07-14_herolist_sample_sort.md) — HeroList 排序：主公卡提到新武将之后、其他未上阵之前 (s1+s1001)

### 拜师系统 (s1)
- [memory/projects/project_hero_sample.md](memory/projects/project_hero_sample.md) — 数据映射、主公卡↔拜将卡关系、编队互斥规则、UI入口
  - [memory/sessions/hero_sample_2026-07-01_troop_mutual_exclusion.md](memory/sessions/hero_sample_2026-07-01_troop_mutual_exclusion.md) — 编队师徒卡互斥拦截 + `_edit_pos` 陷阱 + 替换放行
  - [memory/sessions/hero_sample_2026-07-01_btn_hero_sample_mainui.md](memory/sessions/hero_sample_2026-07-01_btn_hero_sample_mainui.md) — 主界面 btnHeroSample 按钮入口 + MainRightUp 显隐/折叠机制
  - [memory/sessions/herosample_2026-07-02_item_heroid_mismatch.md](memory/sessions/herosample_2026-07-02_item_heroid_mismatch.md) — 主公卡道具 HeroId 错配导致背包使用跳转错误英雄
  - [memory/sessions/herosample_2026-07-02_skill_cost_item_mismatch.md](memory/sessions/herosample_2026-07-02_skill_cost_item_mismatch.md) — 技能LevelItem消耗道具ID与HeroSample发放道具ID不匹配 + 服务端主公卡解锁不回包
  - [memory/sessions/herosample_2026-07-02_skill_detail_popup.md](memory/sessions/herosample_2026-07-02_skill_detail_popup.md) — 技能描述弹窗 ComSkillTips 实现（全赛季通用 UI 模式）
  - [memory/sessions/herosample_2026-07-06_skill_tips_y_drift.md](memory/sessions/herosample_2026-07-06_skill_tips_y_drift.md) — ComSkillTips Y 轴漂移调试：锚点 getHeight 依赖 + FGUI 坐标系详解
  - [memory/sessions/hero_sample_2026-07-07_findTFPos_cross_troop_fix.md](memory/sessions/hero_sample_2026-07-07_findTFPos_cross_troop_fix.md) — 修复 findTFPosByHeroType 只接一个返回值导致跨编队拦截失效
  - [memory/sessions/hero_sample_2026-07-12_defend_troop_mutual_exclusion.md](memory/sessions/hero_sample_2026-07-12_defend_troop_mutual_exclusion.md) — 驻防编队 FightDefendTroopEdit 添加主公卡↔拜将卡互斥拦截
  - [memory/sessions/hero_sample_2026-07-12_weapon_icon_wrong_api.md](memory/sessions/hero_sample_2026-07-12_weapon_icon_wrong_api.md) — 专武图标 API+路径函数双重修复，只改一处资源找不到
  - [memory/sessions/hero_sample_2026-07-12_baishi_redpoint.md](memory/sessions/hero_sample_2026-07-12_baishi_redpoint.md) — 主界面 btnBaiShi 红点：全局 DataMgr 模式 + curSampleHeroType=-1 坑 + 方案A转方案B(服务端推 c_sync_hsample_redpoint) + 动作后补发 s_req 清红点
  - [memory/sessions/hero_sample_2026-07-13_policy_redpoint_plan.md](memory/sessions/hero_sample_2026-07-13_policy_redpoint_plan.md) — 政厅拜师列表项 + MainUI btnPolicy 红点方案：FGUI 绑定分析 + 复用 btnBaiShi DataMgr 模式（待确认）
  - [memory/sessions/hero_sample_2026-07-13_weapon_preview_popup.md](memory/sessions/hero_sample_2026-07-13_weapon_preview_popup.md) — 专武点击复用 n105 弹窗预览：showWeaponTips + 静态 Lv.1 无宝石
  - [memory/sessions/herosample_2026-07-15_comskilltips_fixed_height.md](memory/sessions/herosample_2026-07-15_comskilltips_fixed_height.md) — ComSkillTips 固定 vs 动态高度根因：n8 Auto Size → Height 设置
  - [memory/sessions/hero_sample_2026-07-16_weapon_list_sample_filter.md](memory/sessions/hero_sample_2026-07-16_weapon_list_sample_filter.md) — SpWeaponUnlockList 屏蔽未拥有主公卡 + bDefault 数据源原理
  - [memory/sessions/hero_sample_2026-07-17_player_name_on_card.md](memory/sessions/hero_sample_2026-07-17_player_name_on_card.md) — 主公卡 Card_l 显示玩家名替代"主公" + WarMail 透传 playerName

### 物品系统 (s1~s1001 通用)
- [memory/projects/project_item.md](memory/projects/project_item.md) — 物品ID查询、英雄技能消耗品、觉醒残卷
  - [memory/sessions/item_2026-06-25_skill_exp_chip_ids.md](memory/sessions/item_2026-06-25_skill_exp_chip_ids.md) — 武将技能经验3220/3221和觉醒残卷71001+ ID查询
  - [memory/sessions/herosample_2026-07-02_item_heroid_mismatch.md](memory/sessions/herosample_2026-07-02_item_heroid_mismatch.md) — 主公卡道具 HeroId 错配导致背包使用跳转错误英雄
  - [memory/sessions/item_2026-07-06_herosoul_hero_mapping.md](memory/sessions/item_2026-07-06_herosoul_hero_mapping.md) — HeroSoul↔英雄双向映射关系 (HeroId + HeroSoulID)

### 城池关隘解锁 (s1~s1001 通用)
- [memory/projects/project_cityGate.md](memory/projects/project_cityGate.md) — 通用经验
  - [memory/sessions/cityGate_2026-06-24_unlock_time_sub_table.md](memory/sessions/cityGate_2026-06-24_unlock_time_sub_table.md) — 群组ID动态拼key替代新旧服二选一，按地区配置不同解锁时间

### 联盟 (s1~s9 通用)
- [memory/projects/project_union.md](memory/projects/project_union.md) — 通用经验
  - [memory/sessions/union_2026-06-20_virtual_list_search_sort.md](memory/sessions/union_2026-06-20_virtual_list_search_sort.md) — 虚拟列表搜索排序联动 + CreateGroup 数据结构修复
  - [memory/sessions/union_2026-06-24_entity_script_locate.md](memory/sessions/union_2026-06-24_entity_script_locate.md) — 墨守楼实体脚本定位 + 场景实体查找方法论
  - [memory/sessions/union_2026-07-07_act1026_comstate_hierarchy.md](memory/sessions/union_2026-07-07_act1026_comstate_hierarchy.md) — Act1026 ComState_1~7 FGUI模板与Lua实例引用层级关系

### 冠军拍卖 (s8)
- [memory/projects/project_champion_auction.md](memory/projects/project_champion_auction.md) — 通用经验
  - [memory/sessions/champion_auction_2026-07-21_init_fixes.md](memory/sessions/champion_auction_2026-07-21_init_fixes.md) — 初始适配：价格/时间系统/红点/自动竞价/批量竞价5项修复
  - [memory/sessions/champion_auction_2026-07-23_preview_redpoint.md](memory/sessions/champion_auction_2026-07-23_preview_redpoint.md) — 预览期红点：策划妥协为"进游戏即亮"，c_req_cham_auc_open_status 设 _previewRp

### UI面板架构模式 (s1~s9 通用)
- [memory/projects/project_ui_panel_pattern.md](memory/projects/project_ui_panel_pattern.md) — 不分离 vs 分离、DataMgr/Helper 决策树、项目统计
  - [memory/sessions/ui_panel_pattern_2026-06-26_rageskill_design_analysis.md](memory/sessions/ui_panel_pattern_2026-06-26_rageskill_design_analysis.md) — RageSkill 设计分析 + 全量统计 + 开发选择指南
  - [memory/sessions/session_hero_2026-06-23_panel_logic_pattern.md](memory/sessions/session_hero_2026-06-23_panel_logic_pattern.md) — Panel/Logic 分离模式全景分析与设计原则

### 赛季入场CG (s2~s5 通用)
- [memory/projects/project_season_enter_cg.md](memory/projects/project_season_enter_cg.md) — 通用经验

### 攻略 (s1~s9, s1001 通用，部分逻辑仅 s1)
- [.claude/memory/projects/project_introduction.md](.claude/memory/projects/project_introduction.md) — 通用经验
  - [.claude/memory/sessions/introduction_2026-07-15_sample_shield.md](.claude/memory/sessions/introduction_2026-07-15_sample_shield.md) — s1 拜师承名二级 tab 增加 isOpenSample 服务器屏蔽

### 资源地 (s1~s9, s1001 通用)
- [memory/projects/project_resGround.md](memory/projects/project_resGround.md) — 外城/内城资源地实体脚本、军屯机制、派遣链路
  - [memory/sessions/resGround_2026-07-23_checkBeArray_intercept.md](memory/sessions/resGround_2026-07-23_checkBeArray_intercept.md) — 军屯采集/扫荡 + 内城扩建/扫荡加张春华列阵拦截 (s5~s9)

### 招募/卡池 (s1~s9 + s1001 通用)
- [memory/projects/project_recruit.md](memory/projects/project_recruit.md) — PANEL.create 链路、CardPoolSeasonMod 数据访问、TypeRate 配置、模块注册架构
  - [memory/sessions/recruit_2026-07-24_reward_panel_param_chain.md](memory/sessions/recruit_2026-07-24_reward_panel_param_chain.md) — InitFunc 重构（7参→table传参）+ 301卡池数据链路 + ⚠️ line 24 scriptId bug

### 选洲/出生州 (s1~s9, s1001 通用)
- [memory/projects/project_born.md](memory/projects/project_born.md) — Born 数据表、两套选洲流程、Panel/Logic 分离、ComStateMem 组件、area_birth_status 缓存
  - [memory/sessions/born_2026-07-07_area_birth_status_cache.md](memory/sessions/born_2026-07-07_area_birth_status_cache.md) — area_birth_status 协议缓存收归 USER_DATA_MGR + ChoosePlace/Act1026 comStateMem 渲染

---

> **工作流**: 新会话 → 读本文件 → 按功能模块找 project（忽略赛季号）→ 需要细节再读 session → 都没有就照常做
> **写记忆**: `/summarize-session` → 生成 session 文件 → 自动更新本文件索引
> **搜记忆**: `/find-memory <关键词>`
