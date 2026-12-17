# Claude Code Memory Index

## 用户信息（所有对话共享）
- [memory/user_role.md](memory/user_role.md) — 用户角色与偏好

## 协作偏好（所有对话共享）
- [memory/feedback.md](memory/feedback.md) — 反馈与指导原则

## 项目经验（按功能模块，非赛季）

> **跨赛季说明**: 代码从 s1 流向后续赛季，大部分逻辑 s1→s6 通用。赛季号只是入口目录，不代表隔离。搜"排行榜"命中所有赛季的排行榜经验。

### 排行榜 (s1~s9, s1001 通用)
- [memory/projects/project_rank.md](memory/projects/project_rank.md) — Rank 面板结构、STATE/99999 机制、首占榜协议与时序坑
  - [memory/sessions/resGround_2026-08-17_occ_rank_button.md](memory/sessions/resGround_2026-08-17_occ_rank_button.md) — 资源地跳转首占榜定位等级页签 (s8)
  - [memory/sessions/rank_2026-08-19_rgrank_elseif_pingpong.md](memory/sessions/rank_2026-08-19_rgrank_elseif_pingpong.md) — rgrank 协议 7↔6 死循环根治：删 elseif 乱序同步分支 + 回声字段语义 (s1~s9+s1001)

### 英雄属性 (s1~s1001 通用)
- [memory/projects/project_hero_attr.md](memory/projects/project_hero_attr.md) — 通用经验
  - [memory/sessions/hero_attr_2026-07-10_talk_voice_chain.md](memory/sessions/hero_attr_2026-07-10_talk_voice_chain.md) — Talk 字段完整加载链路 + 空字段兼容性

### 烽火台眼 Flag (全赛季)
- [memory/projects/project_firebeacon_flag.md](memory/projects/project_firebeacon_flag.md) — 烽火台眼/普通烽火台同为 ETYPE_FLAG(87) grdFlag.lua，isFirst 区分；失效条件；相关 ETYPE 对照表（原文件丢失，2026-12-07 按核实事实重建）

### 英雄营地 (s1~s9 + s1001 通用)
- [memory/projects/project_hero.md](memory/projects/project_hero.md) — 架构、按钮绑定、数据流、子面板体系
  - [memory/sessions/session_hero_2026-06-22_liezhuan.md](memory/sessions/session_hero_2026-06-22_liezhuan.md) — 新增列传按钮与文本展示
  - [memory/sessions/session_hero_2026-06-23_panel_logic_pattern.md](memory/sessions/session_hero_2026-06-23_panel_logic_pattern.md) — Panel/Logic 分离模式全景分析与设计原则
  - [memory/sessions/hero_2026-07-14_herolist_sample_sort.md](memory/sessions/hero_2026-07-14_herolist_sample_sort.md) — HeroList 排序：主公卡提到新武将之后、其他未上阵之前 (s1+s1001)

### 武将卡面 Card_l (s1~s9、s1001 通用)
- [memory/projects/project_hero_card.md](memory/projects/project_hero_card.md) — Card_l 控制器体系、setHeroCard 渲染流程、Location/alive 状态机、倒计时三件套
  - [memory/sessions/hero_card_2026-08-07_rebirth_alive_cd.md](memory/sessions/hero_card_2026-08-07_rebirth_alive_cd.md) — 骁魂 alive 控制器（马云禄技能 CD）+ Location 全景 + HeroList 双路径闪烁排查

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

### 补给点 SupplyPoint (联盟补给点全赛季；同盟补给点 s5~s10)
- [memory/projects/project_supply_point.md](memory/projects/project_supply_point.md) — 两种补给点(联盟菜单 / 同盟计策17「连营通辎」)数据源与 isSupplyFlag、能当补给点的实体×拖动处理表(城池/关隘/烽火台/战略要地大营/水寨大营)、拖动 vs 非拖动全部发 s_flag_add_soldier 入口及 eid 传递情况(哪些故意 INVALID_EID)、协议/配置 Const[16~22]/GM 开同盟计策流程
  - [memory/sessions/supply_point_2026-12-07_drag_supply_eid.md](memory/sessions/supply_point_2026-12-07_drag_supply_eid.md) — 拖动去同盟补给点却走向联盟补给点：拖动派遣 5 处 tryFlagAddSoldier 没传 eid(INVALID_EID 服务端默认找)，s5~s10 补 eid 已提交(r84258/r84260) + 各赛季行号表 + 同盟计策 GM 开法 + 测试矩阵 + 跨赛季三方合并模拟法(svn cat -r BASE + diff3 + svn patch --dry-run) + 烽火台眼/战略要地辨析

### 冠军拍卖/跨服拍卖 (s1, s3, s5~s10, s1001；s2/s4 赛季线弃用)
- [memory/projects/project_champion_auction.md](memory/projects/project_champion_auction.md) — 面板体系：数据表(Act1114)、协议(cross_auc)、时间系统与**时区机制**(getTimeInWeek+getDiffTimeZone / [utc]/[t]文本标记)、批量竞价
  - [memory/sessions/champion_auction_2026-07-21_init_fixes.md](memory/sessions/champion_auction_2026-07-21_init_fixes.md) — 初始适配：价格/时间系统/红点/自动竞价/批量竞价5项修复
  - [memory/sessions/champion_auction_2026-07-23_preview_redpoint.md](memory/sessions/champion_auction_2026-07-23_preview_redpoint.md) — 预览期红点：策划妥协为"进游戏即亮"，c_req_cham_auc_open_status 设 _previewRp
  - [memory/sessions/champion_auction_2026-08-11_batch_auction_bugfix.md](memory/sessions/champion_auction_2026-08-11_batch_auction_bugfix.md) — 批量竞价多bug修复(别名/存档key/星石计价/n75)+AI审查三结论澄清+联盟批量同源bug
  - [memory/sessions/champion_auction_2026-08-03_autobid_remove_timer.md](memory/sessions/champion_auction_2026-08-03_autobid_remove_timer.md) — F-0005自动竞价移除+ConAuction controller隐藏机制+倒计时负数钳制+时间边界原理
  - [memory/sessions/champion_auction_2026-11-02_timezone_fix.md](memory/sessions/champion_auction_2026-11-02_timezone_fix.md) — 时区换算修复(已同步s1/s3/s5~s10/s1001,s2/s4弃用)+[utc]/[t]文本标记机制+TIME_UTILS函数表+3处记忆过时更正(协议cross_auc/数据表Act1114)

### 联盟拍卖 UnionAuction (弹窗功能 s1, s3, s5~s10, s1001；s2/s4 无入口)
- [memory/projects/project_union_auction.md](memory/projects/project_union_auction.md) — 协议族/auction_info 字段语义(buyType落锤标记)/竞得判定/ComUnlist 双tab结构/DataMgr 跨季访问器差异表/createPopComPanel 缩放盲区(popComSx/popComSy)
  - [memory/sessions/union_auction_2026-11-13_comunlist_bought_tab.md](memory/sessions/union_auction_2026-11-13_comunlist_bought_tab.md) — ComUnlist 双tab改版：未上架三列+竞得物品整合、零新增协议、Act1114 移植差异、跨季 API 三坑(getNowAuctionList/registerRichTextLink/GEM_SKILL1_LEV_IDX)、tip 缩放根因+数值对账+FGUI↔Unity 坐标语义事实表(pivot/x/y/Inspector 镜像/getWidth 不含缩放)

### 冠军服 Act1093 (s5~s9 通用)
- [memory/projects/project_champion_server.md](memory/projects/project_champion_server.md) — 冠军服热力值评定页面：数据表/协议/FGUI组件/两套角标体系
  - [memory/sessions/champion_server_2026-08-11_reward_tier_ui.md](memory/sessions/champion_server_2026-08-11_reward_tier_ui.md) — 三档奖励改版(Const[10/11/12]+ItemLabel角标)+comScoreMine重构+getWidgetChild多参数路径坑+限时角标来源

### UI面板架构模式 (s1~s9 通用)
- [memory/projects/project_ui_panel_pattern.md](memory/projects/project_ui_panel_pattern.md) — 不分离 vs 分离、DataMgr/Helper 决策树、项目统计
  - [memory/sessions/ui_panel_pattern_2026-06-26_rageskill_design_analysis.md](memory/sessions/ui_panel_pattern_2026-06-26_rageskill_design_analysis.md) — RageSkill 设计分析 + 全量统计 + 开发选择指南
  - [memory/sessions/session_hero_2026-06-23_panel_logic_pattern.md](memory/sessions/session_hero_2026-06-23_panel_logic_pattern.md) — Panel/Logic 分离模式全景分析与设计原则

### Main 左侧槽位 SubComPanel (全赛季通用, 含 s1001)
- [memory/projects/project_main_left_slot.md](memory/projects/project_main_left_slot.md) — 左上任务栏槽位机制：LeftTopComNode图钉+PANEL_HIDE_TASK顶掉groupTask+SubComPanel自适配(tryAdaptSize)+6面板速查表(黑山/城池/兵临城下/蛮王/护商/诛凶)+改位置决策
  - [memory/sessions/main_left_slot_2026-09-24_subcom_mechanism.md](memory/sessions/main_left_slot_2026-09-24_subcom_mechanism.md) — 槽位机制全景：挂载链/位置三层决定/适配原理/FGUI vs 代码改位置 (纯研究)

### HUD 头顶 UI 框架 HudGui (s1~s9, s1001 通用)
- [memory/projects/project_hudgui.md](memory/projects/project_hudgui.md) — 自研 3D HUD 渲染框架：架构/坐标原理/Unity·Lua 链路 + 底部图标布局 + **改C#三步工作流(SLua绑定生成+引擎版本守卫)**
  - [memory/sessions/hudgui_2026-07-30_arch_coord_chain.md](memory/sessions/hudgui_2026-07-30_arch_coord_chain.md) — 架构/坐标/连接链路完整梳理
  - [memory/sessions/hudgui_2026-07-30_bottom_icon_layout.md](memory/sessions/hudgui_2026-07-30_bottom_icon_layout.md) — 底部图标多行换行 + setXY/.x 重叠坑 + 部队状态图标数据来源
  - [memory/sessions/hudgui_2026-08-12_skill_cd_icon.md](memory/sessions/hudgui_2026-08-12_skill_cd_icon.md) — 技能CD图标(生效彩色/冷却扫光) + 协议时序坑(A1字段缓存范式) + conf._cd懒加载 + Lua表引用语义
  - [memory/sessions/hudgui_2026-08-10_hprogressbar_setreverse_engine_guard.md](memory/sessions/hudgui_2026-08-10_hprogressbar_setreverse_engine_guard.md) — HProgressBar 加 setReverse 反向填充 + 改C#三步工作流(SLua Clear/Make 生成绑定 + 引擎版本守卫ENGINE>=43) + timer快照bug修复
  - [memory/sessions/hudgui_2026-08-12_coord_pixel_vs_world.md](memory/sessions/hudgui_2026-08-12_coord_pixel_vs_world.md) — HUD坐标数值全是像素(非米) + Unity坐标空间全景 + 像素数据流不碰Transform + updateBottomIcons数值表
  - [memory/sessions/hudgui_2026-08-12_skill_cd_timer_click_hide.md](memory/sessions/hudgui_2026-08-12_skill_cd_timer_click_hide.md) — 部队头顶cd图标：cd timer改timerHandler自动释放 + 选中态隐藏cd图标 + 两套timer系统(LUA_TIMER/timerHandler底层等价/dt假参数) + visible≠SetActive + clsUI状态机(选中/派遣/死亡) + 敌我共用relation分流

### 富文本 link 点击弹 tip (s1~s9 + s1001 通用)
- [memory/projects/project_richtext_link_tip.md](memory/projects/project_richtext_link_tip.md) — 富文本 `[url={f=2}]` 下划线点击弹描述 tip 全景、FUNC_TBL 功能号、FGUI 触摸事件速查、comCard/rangeTouch 命中拦截
  - [memory/sessions/richtext_link_tip_2026-08-05_xiaohun_click_tip.md](memory/sessions/richtext_link_tip_2026-08-05_xiaohun_click_tip.md) — 骁魂倒计时点击弹描述 + onClickLink/onClick/CaptureTouch 机制 + 编队卡 vs 部署卡覆盖层差异

### 赛季入场CG (s2~s5 通用)
- [memory/projects/project_season_enter_cg.md](memory/projects/project_season_enter_cg.md) — 通用经验

### 攻略 (s1~s9, s1001 通用，部分逻辑仅 s1)
- [.claude/memory/projects/project_introduction.md](.claude/memory/projects/project_introduction.md) — 通用经验
  - [.claude/memory/sessions/introduction_2026-07-15_sample_shield.md](.claude/memory/sessions/introduction_2026-07-15_sample_shield.md) — s1 拜师承名二级 tab 增加 isOpenSample 服务器屏蔽

### 培养指引 CULT_GUIDE (s1~s9, s1001 通用)
- [memory/projects/project_cultivation_guide.md](memory/projects/project_cultivation_guide.md) — 配表 Cultivates/Jumps 两 sheet、updateJumpList 渲染点击链路、k==3 动态列表、两个弹出场景
  - [memory/sessions/cultivation_guide_2026-08-20_occ_rank_jump.md](memory/sessions/cultivation_guide_2026-08-20_occ_rank_jump.md) — 阵容进阶 tab 新增 Jumps[13] 首占榜跳转(38859) resLevel<6 隐藏 (全赛季)

### 跳转系统 JUMP_LIB (全赛季通用)
- [memory/projects/project_jump_lib.md](memory/projects/project_jump_lib.md) — cidx 分发机制/OPEN_PANEL 透传链路/常用 cidx 表/专用函数选型/relativeHero 通道
  - [memory/sessions/cultivation_guide_2026-08-20_occ_rank_jump.md](memory/sessions/cultivation_guide_2026-08-20_occ_rank_jump.md) — OPEN_PANEL 跳 RANK 带参实例 + cidx 选型讲解

### 场景实体点击菜单 scene_menu (s1~s10 通用机制)
- [memory/projects/project_scene_menu.md](memory/projects/project_scene_menu.md) — 两套菜单链路辨析(TroopMenu 插入序 vs clsMenu BTN_SORT_RANK 排序)、OrderMenu 按钮 id 表、三条组装路径、编组按钮两道显示条件、神兽 onClick 双分支 + StateTips 头顶牌三胞胎 + 子节点id反查法、clsMenu FGUI 三件套(MenuBase/listButton/ComOutside03) + 按钮下提示条族(extInfo→ComClassics/ComTips)
  - [memory/sessions/scene_menu_2026-08-24_troop_btn_order.md](memory/sessions/scene_menu_2026-08-24_troop_btn_order.md) — 部曲三按钮顺序调整(集火最右/编组中间) + 黑山军双态 + 资源地敌寇无编组按钮根因 (仅 s8 改动)
  - [memory/sessions/scene_menu_2026-10-14_godbeast_menu_statetips.md](memory/sessions/scene_menu_2026-10-14_godbeast_menu_statetips.md) — 神兽菜单双分支链路 + StateTips 三胞胎辨析(WORLD_UI_2D 头顶牌) + 泰文溢出改错组件纠偏 + GameObject名→子节点id反查法 (s2~s10)

### 跨服GVG联赛 (s1 框架 + s5 联调环境，分支 2026_09_24_gvg)
- [memory/projects/project_gvg.md](memory/projects/project_gvg.md) — 镜像 wuchao 分层框架(LIB/MGR/GAME/ENT_MGR/SCENE/Force实体)、sceneType 双层结构(服务端1014/客户端11)、gvg_war 19对战队协议+战场实体协议(uforce/camp/tower 仅注册 s5 netpconf)、s_look_at 视野上报链、新场景接入 checklist + 坑清单(空格静默失效/坐标系不匹配/sType 非法崩/const 服务端同步冲条目/ROT_CONF 无兜底/addEntity 抽象)
  - [memory/sessions/gvg_2026-10-16_s1_framework.md](memory/sessions/gvg_2026-10-16_s1_framework.md) — 参照乌巢搭 s1 战场框架(场景/实体/四协议骨架) + 12 步场景接入配置 + gvg_war 19 对协议调试指令 + 联调断连分析
  - [memory/sessions/gvg_2026-10-20_s5_lookat_camp_tower.md](memory/sessions/gvg_2026-10-20_s5_lookat_camp_tower.md) — s_look_at 视野上报调试指令 + camp/tower 建筑实体接入(仅s5) + uforce 联调排障（协议收到但不显示三步检查法、需求文档 K-跨服GVG联赛 落盘）
  - [memory/sessions/gvg_2026-10-21_map_cmdinput_drag.md](memory/sessions/gvg_2026-10-21_map_cmdinput_drag.md) — 换 battle_102 地图(边界249415x288000)+场景内 wiz 指令框+拖拽下令(单选)+s_gvg_fmove/fattf 验证测试法
  - [memory/sessions/gvg_2026-10-29_teamhome_ui.md](memory/sessions/gvg_2026-10-29_teamhome_ui.md) — **GVGTeamHome 战队主界面 UI 全流程**：SUB_PANEL 三分页架构(不走 subComPanel 的原因)/19+3对协议接入/TEAM_CHANGE_PTOS 统一兜底刷新/浮层菜单模式/UI 更版容器重构坑/缺口清单现状/invite 下一步
  - [memory/sessions/gvg_2026-11-24_lobby_ui_full.md](memory/sessions/gvg_2026-11-24_lobby_ui_full.md) — **局外 UI 全流程(11-06~11-24)**：进度条(服务端 startTime 锚点)/对阵卡状态机(matchState 16态+entryState 新5态 isEntered)/入场链修通(tryEnterGameplay+closeLobbyPanels)/编队交换独立页化(GVGFormation/GVGPreparation)/队长转让弹窗/结算公示懒加载/SERVER_TIME 对时坑/DataMgr 重构适配(memlist 下沉 TeamPage/TEAM_CHANGE_PTOS 合并)
  - [memory/sessions/gvg_2026-11-24_schedule_page_integration.md](memory/sessions/gvg_2026-11-24_schedule_page_integration.md) — **赛程页接入(11-16~11-24，仅 s5)**：my/score/final 三赛程协议(round=0 当前轮)与 GVG_SCHEDULE_STATUS 状态机、赛程缓存页面自持+懒加载守卫 _pageOpened(子面板 InitFunc 在主面板打开时全量执行)+在途防抖只置位不清、getDisplayDivId 兜底一赛区(divId=0)、areaCount 多份控制器、淘汰赛 round 1~6/bracketType 映射与 comboArea 赛区切换、积分榜 score_rank(GVGScoreRank 弹窗+资料页排名)、入场到点刷新定时器、not virtual list/已删控制器两类报错
  - [memory/sessions/gvg_2026-12-02_commission_exchange_ui.md](memory/sessions/gvg_2026-12-02_commission_exchange_ui.md) — **部曲交换 UI 全量接入(11-26~12-02，仅 s5)**：交换页/获取池/部曲详情弹窗/更换兵种——页面组件地图、四列表数据模型(gvg_lobby_force_info：my_force 含已交换队)与请求时机、选曲卡片 State/MyOp、可获取次数公式(Const5−未交换−已操控)、满兵=武将数×Const18、setComTroopHero 适配、不做入场锁定、FGUI 控制器页id≠下标/gearDisplay2/Look齿轮、静态核对流程、未确定事实清单
  - [memory/sessions/gvg_2026-12-09_team_member_menu_vice.md](memory/sessions/gvg_2026-12-09_team_member_menu_vice.md) — **战队页成员体系(11-25~12-09，仅 s5)**：MemberRow 控制器(c1 身份角标/actionState 3 态/isSelf)、GVGMemberMenu 8 页权限(队长/副队长)与踢人规则、副队长权限同队长、移交队长(副队长目标先撤销再移交)、解散/取消报名确认弹窗(回调 vs 自己监听)、identity 控制器、管理页改逐行成员菜单、成员排序、c_gvg_sync_team 推送重拉、浮层菜单定位(transformPoint)、比较函数 and-or 陷阱
  - [memory/sessions/gvg_2026-12-14_schedule_page_fixes.md](memory/sessions/gvg_2026-12-14_schedule_page_fixes.md) — **赛程页排障与修复(12-13~12-15，仅 s5)**：GVGAreaMatchRow gearIcon customData 覆盖默认图(编辑器/运行时差异)、积分赛未匹配误判轮空与虚拟列表战力复用残留、my_schedule 轮空记录不带 teamId 的占位记录规则、淘汰赛空结构体判空(getValidTeam)/slotState=3(pageId=6)/待开战真实时间/胜败者组晋级名额卡统一 renderQuadCard 固定 state=5、去 sort 保持服务端场次顺序
  - [memory/sessions/gvg_2026-12-15_formation_settroopsnew.md](memory/sessions/gvg_2026-12-15_formation_settroopsnew.md) — **编队页迁到 SetTroopsNew(11-26~12-15，仅 s5，未进游戏验证)**：乌巢 WuChaoTroopEdit 1:1 移植路线(WUCHAO 引用替换表/协议数据转 proxy 形状)、文件内 local proxy、单队 save_force/撤主将 dismiss、兵力=将数×Const18、兵种满级、专精切换面板(ChangeSoldier 主编队同款)、Location=14、FGUI 悬空引用排查与齿轮≠visible 两层开关、属性账本/TroopBuff/HeroCamp 预览原理
  - [memory/sessions/gvg_2026-12-16_teaminfo_clickbg_mask.md](memory/sessions/gvg_2026-12-16_teaminfo_clickbg_mask.md) — **GVGTeamInfo 弹窗点外关闭只在屏幕边缘生效（12-16，仅 s5 修，未进游戏验证）**：根因 getBtnConf 漏绑 clickbg；PANEL_WINDOW 两层机制（基类 modalLayer GRoot 全屏自绑 close + 组件内 clickbg 需面板自绑、base 不兜底）、center(true) 不拉伸宽屏露边、模糊全覆盖≠点击全覆盖；其余 7 赛季副本未绑
  - [memory/sessions/gvg_2026-12-17_commission_formation_checks.md](memory/sessions/gvg_2026-12-17_commission_formation_checks.md) — **部曲交换编队完整性口径（12-16~12-17，仅 s5，未进游戏验证）**：my_force 固定5条含空占位条目→统用 GVG_DATA:isMyForceComplete()（5队且每队heroList≥3）；accessState 新增 UNFINISHED(2) 接入+状态2 credits 0/0；可操控次数 X/Y 分母=getClaimCreditsMax（holdCnt 只算有效部曲）；depositState/entryState=4 判断同修；btnChange 不显示=旧包 XML visible=false（r412935 已删+加 gearDisplay2，运行时 bytes r412966 已同步）；解析脚本 D:\tmp\gvg_row_gear_check.py

### 编队属性账本 getAttrInfoTbl + 属性预览 TroopBuff (全赛季通用，主编队/乌巢/GVG 共用)
- [memory/projects/project_troop_attr.md](memory/projects/project_troop_attr.md) — getAttrInfoTbl 返回表(按属性×来源记账)、18 种来源各自的数据来源、flags 划账、TROOP_BUFF 的 isWuChao 分叉与 proxy 契约、带兵口径(主城/乌巢/GVG)、乌巢服务端快照(50级/0星/锻造+10%)为何"全满"
  - [memory/sessions/gvg_2026-12-15_formation_settroopsnew.md](memory/sessions/gvg_2026-12-15_formation_settroopsnew.md) — GVG 编队页里的属性预览实例：每将 +10% 来自专武锻造属性 9001，不是技能

### 神兽系统 GodBeast (s2~s10 通用；计策使用面板 s5~s10)
- [memory/projects/project_godbeast.md](memory/projects/project_godbeast.md) — 神兽阁/世界实体/数据流两处UI数据源/协议族(op_remove=操控者变更勿挂业务·实体层AOI勿挂)/阵亡计策终止推c_check定案/GM测试三步速查
  - [memory/sessions/godbeast_2026-11-13_ustrategy_die_ui_clear.md](memory/sessions/godbeast_2026-11-13_ustrategy_die_ui_clear.md) — 计策神兽阵亡UI残留全案：根因在服务端(阵亡未清数据)+方案四轮演进(最终服务端推c_check客户端零改动)+计策图标拉取点穷举(交互才刷设计)+GM流程与纯客户端伪造按钮红线

### 资源地 (s1~s9, s1001 通用)
- [memory/projects/project_resGround.md](memory/projects/project_resGround.md) — 外城/内城资源地实体脚本、军屯机制、派遣链路
  - [memory/sessions/resGround_2026-07-23_checkBeArray_intercept.md](memory/sessions/resGround_2026-07-23_checkBeArray_intercept.md) — 军屯采集/扫荡 + 内城扩建/扫荡加张春华列阵拦截 (s5~s9)
  - [memory/sessions/resGround_2026-08-17_occ_rank_button.md](memory/sessions/resGround_2026-08-17_occ_rank_button.md) — 攻占排行榜跳转按钮 + Rank 等级页签定位 + OrderMenu 新增按钮流程 (s8)

### 招募/卡池 (s1~s9 + s1001 通用)
- [memory/projects/project_recruit.md](memory/projects/project_recruit.md) — PANEL.create 链路、CardPoolSeasonMod 数据访问、TypeRate 配置、模块注册架构
  - [memory/sessions/recruit_2026-07-24_reward_panel_param_chain.md](memory/sessions/recruit_2026-07-24_reward_panel_param_chain.md) — InitFunc 重构（7参→table传参）+ 301卡池数据链路 + ⚠️ line 24 scriptId bug
  - [memory/sessions/recruit_2026-07-27_s3_preview_future_hero.md](memory/sessions/recruit_2026-07-27_s3_preview_future_hero.md) — s3 预览未来武将 + HeroBase 放开 allHeroTbl 过滤 + 技能卡点击 TYPE.REWARD 跳特殊技能页

### 选洲/出生州 (s1~s9, s1001 通用)
- [memory/projects/project_born.md](memory/projects/project_born.md) — Born 数据表、两套选洲流程、Panel/Logic 分离、ComStateMem 组件、area_birth_status 缓存
  - [memory/sessions/born_2026-07-07_area_birth_status_cache.md](memory/sessions/born_2026-07-07_area_birth_status_cache.md) — area_birth_status 协议缓存收归 USER_DATA_MGR + ChoosePlace/Act1026 comStateMem 渲染

### 起名/改名 SetUserName (s1~s9, s1001 通用)
- [memory/projects/project_setusername.md](memory/projects/project_setusername.md) — PlayerName guide 四态面板/新手引导触发链(innbTag+PRE_NEWBIE_TAG_2)/断点续跑("innb"/"step"/store=4)/内服测试三方案
  - [memory/sessions/setusername_2026-10-08_nb_guide_trigger_research.md](memory/sessions/setusername_2026-10-08_nb_guide_trigger_research.md) — 起名触发链全景 + 校验规则 + 内服跑起名三方案（纯研究）

### 问卷系统 Questionnaire 问卷星 (s1~s9, s1001 通用)
- [memory/projects/project_questionnaire.md](memory/projects/project_questionnaire.md) — 问卷星外链邮件领奖全链路：客户端只开浏览器+领邮件附件(s_got_mail_item)，作答状态靠服务端回调(sojumpparm 四元组)；≠谜题riddle/chenQing问答

### 谜题活动 Act1076/Act1084 (s1~s9, s1001 通用)
- [memory/projects/project_riddle.md](memory/projects/project_riddle.md) — 通用经验（配置表/协议/求助分享链路）
  - [memory/sessions/riddle_2026-07-28_protocol_adapt_share_merge.md](memory/sessions/riddle_2026-07-28_protocol_adapt_share_merge.md) — riddle 协议适配（userAnswered/useHelpCnt/submit 回传选择+正解）+ 求助分享统一到 RIDDLE_HELP 按 actId 分发

### 活动系统 Activity 双表 (全赛季通用)
- [memory/projects/project_activity.md](memory/projects/project_activity.md) — ActType/Activity 双 sheet 结构、actId≠actType、活动开启走服务器 start_act、F10 开活动链路与 qcdata GM 工具、Act_Time 排期表 NewSrv 新老服分流与内服固定生效
  - [memory/sessions/activity_2026-08-19_f10_start_act_1105.md](memory/sessions/activity_2026-08-19_f10_start_act_1105.md) — 1105 钓鱼大赛不在 F10 开活动列表：Activity sheet 缺 ActType=1105 行
  - [memory/sessions/activity_2026-10-08_act_time_newsrv_inner.md](memory/sessions/activity_2026-10-08_act_time_newsrv_inner.md) — 内服固定生效 NewSrv 排期：isDev 双端对称(isWinPlatform_Debug/GAME.IS_DEV) + 内服判定辨析(彩蛋≠内服)

### 红点系统 RedPoint (s1~s9 + s1001 通用)
- [memory/projects/project_redpoint.md](memory/projects/project_redpoint.md) — 两层框架(RP_ACTIVITY 服务端协议管页签/HUD + RP_ACT_xxx 数据协议管按钮) + **接框架vs本地判定(消费范围定,Act1138回退定案)** + 新活动接红点四步法 + updateRedPoint 动态红点 + actId≠actType 踩坑
  - [memory/sessions/redpoint_2026-09-01_act1105_full_chain.md](memory/sessions/redpoint_2026-09-01_act1105_full_chain.md) — Act1105 红点全链路实施：四步法首发 + 服务端主路实验(注释子模块页签仍亮) + 判定口径锚定面板决策 + 按钮三件套模板

### 钓鱼小游戏 Act1105 (s1~s9, s1001 全量同步)
- [memory/projects/project_act1105_fishing.md](memory/projects/project_act1105_fishing.md) — 页面地图/协议全家/配置表/评分公式/玩法状态机/spine表现层(⚠️AnimationName同名短路+GoWrapper坐标链/setNativeObject替换displayObject)/震屏拉近方案A(GGroup级联+成员中心pivot)/暂停门计时架构/资源路径/红点已实施(actId=132)/按钮特效单多实例选型(⚠️multi锚点必须Component)
  - [memory/sessions/act1105_fishing_2026-08-25_s9_full_flow.md](memory/sessions/act1105_fishing_2026-08-25_s9_full_flow.md) — 全流程接入：7面板+6组协议+结算哨兵+图鉴选中不重建列表+OpenDays活动天序号
  - [memory/sessions/act1105_fishing_2026-09-01_datamgr_marks_playcnt.md](memory/sessions/act1105_fishing_2026-09-01_datamgr_marks_playcnt.md) — DataMgr从零建(注册三触点)+图鉴NEW/结算三标记+weight×100归一+鱼饵改每日次数(c_req_fish_info改名)+getPanel查不到SUB_COM坑+活动天自然日
  - [memory/sessions/act1105_fishing_2026-09-03_pause_playcnt_tips_spine_fixes.md](memory/sessions/act1105_fishing_2026-09-03_pause_playcnt_tips_spine_fixes.md) — 暂停门(计时dt化照Act1070)+次数消耗后移到抛竿(btnPaoGan发s_start_fish)+btnTips n1/n2转发交互+spine同名短路顿挫根治(直调state:SetAnimation)
  - [memory/sessions/act1105_fishing_2026-09-04_shake_zoom_spine_linegraph.md](memory/sessions/act1105_fishing_2026-09-04_shake_zoom_spine_linegraph.md) — 震屏/拉近方案A(GGroup位移级联+成员中心pivot缩放,Const14~17倍率)+spine迁lineGraph(GoWrapper坐标链/SetSize(0,0)坑)+力竭停震+失败结算idle2+完美窗口固定锚定定稿
  - [memory/sessions/act1105_fishing_2026-09-07_fake_bait_glist_layout.md](memory/sessions/act1105_fishing_2026-09-07_fake_bait_glist_layout.md) — Task面板假鱼饵3381×RewardPlayTime + GList显示不出根因(流式换行×水平滚动方向错配)+setWidth诊断法+fgui_hierarchy实例展开坑
  - [memory/sessions/redpoint_2026-09-01_act1105_full_chain.md](memory/sessions/redpoint_2026-09-01_act1105_full_chain.md) — 红点全链路实施（同红点系统模块，双索引）
  - [memory/sessions/act1105_fishing_2026-09-16_video_bg_blackscreen_material_window.md](memory/sessions/act1105_fishing_2026-09-16_video_bg_blackscreen_material_window.md) — 背景视频链路全景(预载/预播/复用RT·仅s1·旧赛季死代码) + 进Game偶发黑屏根因(FGUI首帧材质空窗口,Debug.Break定案) + NTexture缓存
  - [memory/sessions/act1105_fishing_2026-09-18_bitecap_tapeff_multieff.md](memory/sessions/act1105_fishing_2026-09-18_bitecap_tapeff_multieff.md) — 上钩被打断(onBite清未决fallTimer)+点按得分夹紧(照长按math.min)+点按/拉杆特效addEffectGoMulti多实例(ComBtnEffect锚点/单多实例选型表/GoWrapper场景挂载链/UI命名反转)
  - [memory/sessions/act1105_fishing_2026-09-18_s1_pc_weaknet_batch.md](memory/sessions/act1105_fishing_2026-09-18_s1_pc_weaknet_batch.md) — 弱网两连修(抛竿回包本地扣次数直显+btnExit `or _casting`补结算/FULL_SCREEN隐藏不重建恢复显示要补刷) + PC键盘(轮询GetKeyDown/Up映射触摸·无KeyUp的hook不可用/空格状态主按钮/ESC→PHONE_BACK._quitFunc链路) + 面板补全(排行截止倒计时Const[20].**Value1**/图鉴默认选中NEW+scrollToView/Task跳转TaskKind分流) + **weight×1000四入口**(推翻×100·分享卡服务端组装·总分服务端直读) + HelpDes帮助按钮机制(btnRule零代码自动绑) + 中文控制器名安全结论
  - [memory/sessions/act1105_fishing_2026-09-18_sound_effects.md](memory/sessions/act1105_fishing_2026-09-18_sound_effects.md) — 19条音效接入(Sound表Comment驱动·仅s1)：三渔场amb 10566~68/按压音矩阵(摁对同得分口径·长按按下不播)/10559每方向首按/10562力竭才播/循环句柄三件套+ReleaseFunc兜底
  - [memory/sessions/act1105_fishing_2026-09-22_x5_adapt_video_bg_refactor.md](memory/sessions/act1105_fishing_2026-09-22_x5_adapt_video_bg_refactor.md) — 华为X5适配终版(视频黑边三层模型·bgLoader蹭getImgBgList名单·lineGraph钉中心保spineX/Y参照系·n67归组关联) + 两类resize失效bug(pivot增量漏加/shake基准stale→onAdapt重置) + s1鱼竿消失=autocode Spine表漏50014(全赛季·配置侧修) + pcall吞错要打err

### 特技道具抽取 Act1138 (活动 s4~s10, 累抽功能仅 s10)
- [memory/projects/project_act1138.md](memory/projects/project_act1138.md) — 面板体系/配置表/协议族(exclusive_draw)/actId=171≠actType/累抽弹窗TimesReward/本地红点/奖励展示两轨制
  - [memory/sessions/act1138_2026-11-10_cum_reward_full_chain.md](memory/sessions/act1138_2026-11-10_cum_reward_full_chain.md) — 累抽奖励全链路(s5~s10) + addItem冗余审查(#117574) + 红点空锚点修复 + return bug + 红点接框架→回退定案(消费范围判断) + season_merge.py 修复

### FGUI 包/资源框架 (全赛季通用，含 s1001)
- [memory/projects/project_fgui_package.md](memory/projects/project_fgui_package.md) — FGUI 包：资源目录结构/guiTemplate↔assets加载链路/branch多语言分支机制/FUI bytes二进制格式与解析方法
  - [memory/sessions/fgui_package_2026-07-31_branch_i18n_crash.md](memory/sessions/fgui_package_2026-07-31_branch_i18n_crash.md) — 换越南/英语打开Act1003崩溃：根因Activity包ButtonHeroName分支映射断裂 + 完整bytes解析定位法
  - [memory/sessions/fgui_package_2026-08-12_hierarchy_exporter_props.md](memory/sessions/fgui_package_2026-08-12_hierarchy_exporter_props.md) — 增强FGUIHierarchyExporter：导出控件属性+齿轮全貌(gear=)+atlas加载回退

### FGUI 事件系统 EventContext (全赛季通用，含 s1001)
- [memory/projects/project_fgui_event_context.md](memory/projects/project_fgui_event_context.md) — EventContext 是 C# 原生对象/完整触摸调用链/Lua 注册 API 表/CaptureTouch vs StopPropagation 原理/冒泡·三阶段·触摸捕获
  - [memory/sessions/fgui_event_context_2026-08-12_capture_stoppropagation.md](memory/sessions/fgui_event_context_2026-08-12_capture_stoppropagation.md) — context:CaptureTouch/StopPropagation 是什么·在哪定义·完整调用链（纯研究无改动）

### 音频系统 Wwise (全赛季通用)
- [memory/projects/project_sound_wwise.md](memory/projects/project_sound_wwise.md) — **新旧双管理器辨析**(WWISE_MANAGER事件名驱动 vs SOUND_MANAGER legacy ResName路径)、playEffectById接入法、循环句柄releaseAudio模式、**clsAudio生命周期原理**(一次性播完回调自动release·循环必须手动停·非AudioSource走GO池+PostEvent)、Sound.lua表结构(Comment=策划时机规格)
  - [memory/sessions/act1105_fishing_2026-09-18_sound_effects.md](memory/sessions/act1105_fishing_2026-09-18_sound_effects.md) — 钓鱼19条音效全量接入实战(双索引，主记录在钓鱼模块)

### FGUI 渲染材质时序 NGraphics (全赛季通用)
- [memory/projects/project_fgui_render_material.md](memory/projects/project_fgui_render_material.md) — **setTexture 不同步挂材质**/新面板首帧整面板无材质窗口(NGraphics构造无材质,每帧graphics.Update才挂sharedMaterial)/spine等3D内容不受影响/共享NTexture安全性/GLoader.Dispose不销毁setTexture纹理/Debug.Break抓帧调试法
  - [memory/sessions/act1105_fishing_2026-09-16_video_bg_blackscreen_material_window.md](memory/sessions/act1105_fishing_2026-09-16_video_bg_blackscreen_material_window.md) — 发现现场：全屏视频背景偶发黑屏→Debug.Break定格→GLoader Materials空→按钮同验定案（主记录在钓鱼模块，双索引）

### 渠道/地区/审核判断体系 (全赛季通用，含 s1001)
- [memory/projects/project_channel_region.md](memory/projects/project_channel_region.md) — 发行渠道/地区/送审/版署判断：funclib isXxxProxy/isChinaMainLand/isCheckMode/isAuditPkg + channelConfig AREA→PROXY 三级表 + qcf11 GM 面板 + 内服判定 isWinPlatform_Debug(彩蛋≠内服)
  - [memory/sessions/channel_region_2026-08-06_proxy_checkmode_audit.md](memory/sessions/channel_region_2026-08-06_proxy_checkmode_audit.md) — 全景梳理 + GM 面板开关 + 罗哥"按包vs按服"讨论（纯研究）

### 装扮系统 DressUp (s1~s9 通用)
- [memory/projects/project_dressup.md](memory/projects/project_dressup.md) — tab三级结构/数据双表/勋章三种/跳转机制 + 聊天与面板两套渲染路径/两个ChampionMedal数据源辨析
  - [memory/sessions/dressup_2026-08-12_champion_medal_22003.md](memory/sessions/dressup_2026-08-12_champion_medal_22003.md) — 新增巅峰服勋章22003显示 + 跳转两bug修复(_wdSubTab覆盖/Tab控制器设错) + level越界保护
  - [memory/sessions/dressup_2026-08-12_chat_medal_champion.md](memory/sessions/dressup_2026-08-12_chat_medal_champion.md) — 聊天频道22003不显示:getOfficialMedalIcon漏查ChampionMedal表+调用方fallback修复(仅s6)
  - [memory/sessions/dressup_2026-08-13_champion_medal_icon_level_clamp.md](memory/sessions/dressup_2026-08-13_champion_medal_icon_level_clamp.md) — getChampionMedalIcon加level clamp(#tbl)防officialLv>3聊天图标查不到+按level查表越界排查

### 跑马灯/公告 notification (s1~s9 + s1001 通用)
- [memory/projects/project_marquee.md](memory/projects/project_marquee.md) — 两类协议/渲染类层级/msg 嵌套 langId 多语言机制/Language 表体系
  - [memory/sessions/marquee_2026-08-19_multilang_nested_langid.md](memory/sessions/marquee_2026-08-19_multilang_nested_langid.md) — 多语言改造定案：服务端嵌套 langId 结构，客户端零改动（adjustMarqueeArgs 特判被否）

### 聊天 chatLibrary (s1~s9, s1001 通用)
- [memory/diagrams/chatLibrary/](memory/diagrams/chatLibrary/) — chatLibrary.lua 模块结构 PlantUML 图：总览(11 功能区/全部公开函数/依赖) + 分享渲染分发表(SHARED_MSG_RENDERER→40 渲染器→FGUI 组件)。函数库非 OOP 类，是 CHAT_DATA_MGR 代理
- [memory/projects/project_chat_share.md](memory/projects/project_chat_share.md) — **聊天分享全链路五注册点接入清单**(协议/发送类/shareMsgTbl白名单/渲染器/小窗文案)：服务端 extendStr 口径、srvId 取值链、FGUI 卡片+弹窗组件惯例、FULL_SCREEN 弹窗背景三态(notBlur黑屏坑)
  - [memory/sessions/chat_share_2026-09-07_act1105_fish_share_full_chain.md](memory/sessions/chat_share_2026-09-07_act1105_fish_share_full_chain.md) — Act1105 钓鱼图鉴分享首发：五注册点全打通 + 联调修复(score自算/srvId fallback) + notBlur 黑屏排查

### 玩家信息缓存 GameplayCache (全赛季通用, base 模块)
- [memory/projects/project_gameplay_cache.md](memory/projects/project_gameplay_cache.md) — 全局玩家资料缓存：写入路径表/updateTime 分叉机制/字段级时序保护/「缓存优先」getter 模式
  - [memory/sessions/gameplay_cache_2026-08-14_medal_time_guard_field_merge.md](memory/sessions/gameplay_cache_2026-08-14_medal_time_guard_field_merge.md) — 聊天勋章同一玩家不一致排查：时序保护整体拒绝→字段级合并修复 + GM指令改服务器时间坑 + setChatMsgList/__msgList 数据链讲解

### 值日打包工具链 duty_pack (仓库级，无赛季概念)
- [memory/projects/project_duty_pack.md](memory/projects/project_duty_pack.md) — **值日管家手册**：版本号机制/每日流程命令/后台矩阵/SVN安全使用边界/生成新周值日清单工作流/**Y11ServerConfigTool 值日优先**/本机 1080 代理转发已配
  - [memory/sessions/duty_pack_2026-09-08_weekly_duty_full_guide.md](memory/sessions/duty_pack_2026-09-08_weekly_duty_full_guide.md) — 首次值日全景：278/279 数字锚点、打02资源时间窗、PM 服务器清单模式、海外(东南亚9/17公测/韩国9/22删档)节奏、serverInfoCode 执行偏差
  - [memory/sessions/duty_pack_2026-11-17_y11serverconfigtool_proxy.md](memory/sessions/duty_pack_2026-11-17_y11serverconfigtool_proxy.md) — Y11ServerConfigTool 逆向全貌/四页签用法与边界(值日优先用)/SOCKS 1080 portproxy 打通/版本号假期断档校准/seasonFileInfo·INSTALL_VERSION.SCRIPT 机制
  - [memory/sessions/login_patch_2026-11-17_verify_stuck_holystele.md](memory/sessions/login_patch_2026-11-17_verify_stuck_holystele.md) — 值日玩家问题：卡"检验资源合法性"排查全案（双索引，主记录在登录热更补丁模块）

### 登录热更补丁 login_patch (全赛季通用, base 层)
- [memory/projects/project_login_patch.md](memory/projects/project_login_patch.md) — btnEnter→tryLogin 闸门链/PATCH_UPDATE 八状态机(检验资源合法性=PanelState[6])/一文件一zip CDN补丁体系/downPatchRec断点缓存坑/双日志排查法(login.log不记Lua错误)/LOGIN_LOAD后半段三任务加权与卡点二分法/赛季世界地图资产(WORLD_ASSET)损坏即卡95%且清数据无效
  - [memory/sessions/login_patch_2026-11-17_verify_stuck_holystele.md](memory/sessions/login_patch_2026-11-17_verify_stuck_holystele.md) — 卡"检验资源合法性"全案：holySteleData 坏 zip 四层原因链(杀软锁_temp→坏zip缓存命中→解压静默失败→md5 nil format崩溃断自愈) + 玩家自救话术(删Data文件夹=btnClean)
  - [memory/sessions/login_patch_2026-11-21_world5_asset_stuck_95.md](memory/sessions/login_patch_2026-11-21_world5_asset_stuck_95.md) — 正式服Z3(S5)卡"正在載入遊戲資源..."95%全案：world_5资产损坏NRE被吞(c_login_ok→userDataMgr→WorldDataManager) + login.log会话二分定位 + SVN单文件回退SOP(TortoiseSVN三种回退操作/message格式判读/回退≠删除) + 真机日志获取(安卓adb/iOS Xcode容器) + 与holyStele案对照(清数据不可救vs可救)

### 工具能力 (环境级，跨模块)
- [memory/projects/project_tool_xlsx_doc.md](memory/projects/project_tool_xlsx_doc.md) — req-analyze/req-load skill: 需求文档分析落盘 requirements/ + 跨会话重建（提取脚本+两遍法看图+踩坑）

---

> **工作流**: 新会话 → 读本文件 → 按功能模块找 project（忽略赛季号）→ 需要细节再读 session → 都没有就照常做
> **写记忆**: `/summarize-session` → 生成 session 文件 → 自动更新本文件索引
> **搜记忆**: `/find-memory <关键词>`
