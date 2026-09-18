---
project: hudgui
date: 2026-07-30
seasons: s1~s9, s1001 通用
description: 自研 3D HUD 渲染框架（头顶血条/名字/图标）——架构、坐标原理、Unity/Lua 连接链路
related_projects:
  - project_ui_panel_pattern
---

# HUD 头顶 UI 框架 HudGui (s1~s9, s1001 通用)

## 是什么 / 和 FGUI 的关系

HudGui 是一套**自研的 3D 空间 HUD 渲染框架**，专门画"挂在 3D 物体头顶、跟着世界坐标走"的东西（血条、名字、状态图标）。和 FGUI **不是一回事**：
- FGUI 管传统 2D 面板（背包/主城 UI）
- HudGui 管场景里随 3D 角色移动的 HUD

两者通过**共用 FairyGUI 的 StageCamera**衔接（HUD 的像素尺度用 `StageCamera.unitsPerPixel` 算，保证视觉尺度统一）。

## 核心文件

| 角色 | 路径 |
|------|------|
| 渲染总控(单例) | Assets/csharp/external/HudGui/HRenderer.cs |
| HUD 锚点 | Assets/csharp/external/HudGui/HTemplate.cs |
| 绘制元素基类 | Assets/csharp/external/HudGui/HWidget.cs |
| 图片 | Assets/csharp/external/HudGui/HImage.cs |
| 文字 | Assets/csharp/external/HudGui/HText.cs |
| 进度条 | Assets/csharp/external/HudGui/HProgressBar.cs |
| 动态图集 | Assets/csharp/external/HudGui/HDynamicAtlas.cs |
| 字体封装(单例) | Assets/csharp/external/HudGui/HFont.cs |
| 图像 shader | Assets/csharp/external/HudGui/Resources/Hud-Image.shader (Shader.Find "HudGui/Image") |
| 烤文字 shader | Assets/csharp/external/HudGui/Resources/Hud-CopyText.shader, Hud-CopyText-Outline.shader |
| **Unity 每帧驱动** | Assets/csharp/engine/gameRootScript.cs:236 (Update 里调 HRenderer.inst.updateLogic()) |
| **SLua 类型注册** | Assets/slua/Editor/CustomExport.cs:119-126 |
| SLua 绑定胶水 | Assets/slua/LuaObject/Custom/BindCustom.cs:168-175 + Lua_HudGui_*.cs (自动生成,勿手改) |
| **Lua 锚点封装** | {sN}/module/sceneUI/hudBase.lua (clsHudBase, 父类 clsUIBase) |
| Lua 组件工厂 | base/module/uifunclib.lua: createHudProgressBar(:2103) / createHudImage(:2113) |
| Lua 相机控制 | {sN}/module/sceneCamera/cameraHandler.lua: setVisible(:352) / setRenderCam(:671) |

## 类图

```
HRenderer (单例) ──持有──▶ BatchInfo (一个材质=一个batch)
                            │  batchedTransforms/Rects/UVs/TexelSizes/Borders/Colors/Effect
                            │  allTemplates[] / allTemplateTransforms(TransformAccessArray)
                            │  draw(cam): CullingJob(Burst并行剔除) → SortJob → fillBatch
                            └─ HUDRenderPass (URP ScriptableRenderPass → DrawMeshInstanced)
                                  ▲
HTemplate (锚点) ──batch引用─┘
  - transform: Transform  ★Unity世界坐标来源
  - x,y,scale,alpha,sortingOrder,visible
  - children: List<HWidget>
  + AddChild/Dispose/fillBatch/CompareTo(按sortingOrder+相机距离排)
        │ parent (1..* 组合)
        ▼
HWidget (基类): x,y,scale,color,visible, effect ; fillBatch→applyBatch
  △ 继承
  ├─ HImage (图标/九宫格): url,w,h,border ; setUrl/setScaleGrid
  ├─ HText (文字,可多quad): text/fontSize/isNum/boldSize ; setText
  └─ HProgressBar (进度条): 按 progress 裁 UV+rect ; setProgress

基础设施(被上面引用):
  HDynamicAtlas (2048² RenderTexture 动态图集 + 网格池 + refCnt引用计数)
  HFont (包 Unity Font, getCharInfo/prepareCharacters)
  RenderingUtility (nineSquareGridMesh 九宫格单位mesh, CopyTexture)
```

## 核心设计点（为什么这么设计）

| 设计点 | 位置 | 解决什么 |
|--------|------|----------|
| GPU Instancing 批渲染 | HRenderer.cs:353 DrawMeshInstanced, 单批≤1022 | 1000个血条传统UI要1000 drawcall，这里几个全画完 |
| 动态图集 HDynamicAtlas | 一张2048² RenderTexture | Instancing前提：所有元素必须同材质同纹理，所以图标/文字全烤进一张大图 |
| 网格池+引用计数 | GridQueue.freeQueue + TextureData.refCnt | 图集空间复用；widget Dispose时refCnt--，归零格子回收 |
| Burst+Job 并行剔除 | HRenderer.cs:226 CullingJob:IJobParallelForTransform | 视锥剔除放多线程；TransformAccessArray是给Job用的 |
| URP ScriptableRenderPass | HRenderer.cs:306 HUDRenderPass | 正确接入URP管线，而非MonoBehaviour老接口 |
| 组合模式 | HTemplate(位置)+HWidget(画什么) | 锚点和绘制内容解耦，一个头顶可挂血条+名字+图标 |
| CPU 排序 | shader里ZTest Off | HUD不参与深度测试，靠SortJob+CompareTo按sortingOrder+距离排 |

## 坐标变换原理（重点，最难重新推导）

**两层坐标必须分清：**

1. **世界坐标层** = `HTemplate.transform`（Unity World Space）。业务方把实体 GameObject 的 Transform 传进来，HUD"贴在3D物体头顶"全靠它。剔除用 `camera.worldToCameraMatrix`+`projectionMatrix`（HRenderer.cs:266-273）。

2. **像素局部坐标层** = `HWidget.x/y/w/h`（像素单位，相对锚点中心）。`HTemplate.x/y` 也是像素偏移，widget 再叠加一层。最终 rect = `(parent.x + x, parent.y + y, w, h) * lossyScale`（见 HProgressBar.cs:54 / HImage.cs:79）。

3. **shader 里两层合起来**（Hud-Image.shader:73-82，关键）：
```c
posView  = MV × (0,0,0)                          // 锚点视图空间位置(世界坐标变换来)
v.vertex.xy *= rect.zw                           // 单位网格顶点 × (像素宽,像素高)
v.vertex.xy += rect.xy + 九宫格border偏移
fScale   = 随视图z距离变化的曲线(0.02近→0.65远)     // 距离自适应缩放
o.vertex = P × ( posView + quadPos × fScale )     // 像素偏移经fScale转视图空间,再投影
```
**结论**：HUD 位置=Unity世界坐标（决定贴场景哪个3D点）；HUD大小=像素（决定画多大）；fScale 把像素按距离折算成视图空间尺寸再投影 → 近大远小，但缩放曲线被fScale调节过（非纯线性透视，常数0.65/0.02/1.25/0.014/800由美术调）。

**为什么不用 WorldToScreenPoint 画成2D**：那样成纯billboard无透视感。这套让HUD在3D空间有深度感地跟随。代码里的 `WorldToScreenPoint`（HRenderer.cs:105）**只用于点击HUD时附近其他HUD变透明的效果**，不是定位用。

## 坐标空间全景：HUD 数值是像素，不是米

> 高频认知误区："`updateBottomIcons` 的数值对应 Unity 什么坐标？Unity 默认 1m，项目里 Lua 对应多少？" —— 答案是 HUD 数值是像素，和米无关。

**Unity 坐标空间链**：`Local ─(父矩阵)→ World ─(worldToCameraMatrix)→ View ─(projectionMatrix)→ Clip·NDC ─(视口映射)→ Screen`（World 层 1 单位≈1 米，Screen 层是像素、左下 0,0）。

**HUD 是"世界坐标锚点 + 像素绘制"混合体**：位置用 World(`HTemplate.transform`)，尺寸/排列用像素(`HWidget.x/y/w/h`)，fScale 把像素折算成视图空间尺寸再投影。

**业务层数值全是像素**（entityInfoIcon.lua `updateBottomIcons`）：`BOTTOM_ICON_WIDTH=26`、`gap=5`、`_temp:setXY(0,20)` 抬高锚点、`posY=-95`(FightIconHud 锚点下方)/`115`(上方)。y 正方向**向上**（与屏幕坐标 y 向下相反）。居中 `startX=-totalWidth/2+halfW`。

**关键纠正**：① Lua 写的 HUD 数值是像素**不是米**，不存在"像素对应几米"的固定换算；② 像素↔世界桥梁是 `StageCamera.unitsPerPixel`+shader `fScale`，fScale 随距离变非常数；③ 真正对应"世界坐标(米)"的是实体 `Transform.position`，Lua 不写其值，由场景/引擎层设；④ widget 数据流不碰 Unity Transform（widget 非 GameObject），直接喂 `DrawMeshInstanced`。

## Unity 连接

- 挂载：`HRenderer` 构造时 `RenderPipelineManager.beginCameraRendering += BeginCameraRendering`（HRenderer.cs:162）
- 每帧：URP 渲染 **FairyGUI.StageCamera.main** 时回调（HRenderer.cs:168 只认这个相机）→ HUDRenderPass 入队 → DrawMeshInstanced
- 驱动：唯一C#引用点是 gameRootScript.cs:236 的 `HRenderer.inst.updateLogic()`
- **懒加载**：HRenderer 无显式 Instantiate 调用点。它在第一个 HTemplate 构造时（HTemplate.cs:36 访问 `HRenderer.inst.batch`）才被创建。之后 gameRootScript 每帧驱动。

## Lua 连接（SLua，非xlua/tolua）

三层桥接：①CustomExport.cs:119-126 注册8类型 → ②自动生成 Lua_HudGui_*.cs（勿手改）→ ③Lua业务层。

Lua 可调关键方法：
- `HudGui.HTemplate(transform)` → setSortingOrder/AddChild/Dispose
- `HudGui.HImage(url,x,y,w,h,autoSize)` / `HudGui.HProgressBar(url,x,y,w,h)` / `HudGui.HText(text,x,y,fontSize,isNum,boldSize)`
- `HudGui.HRenderer.inst` → setVisible/setRenderCam/updateLogic
- 工厂：UI_FUNCLIB.createHudImage / createHudProgressBar
- 实体拿 Transform：`goNode/base.lua` clsNode:getTransform() 返回 `self._rootUd.transform`

## 端到端调用链

```
━━━ 创建(Lua驱动) ━━━
场景实体UI(clsUIBase) → hudBase.lua:12 template=HudGui.HTemplate(owner:getTransform())
  → C# new HTemplate(tf) → 访问 HRenderer.inst.batch ★HRenderer此刻懒加载诞生
  → UI_FUNCLIB.createHudImage/createHudProgressBar 或 HudGui.HText
  → template:AddChild(widget)
  → cameraHandler.lua:671 HRenderer.inst:setRenderCam(cam)

━━━ 每帧渲染(C#驱动,Lua不参与) ━━━
gameRootScript.Update() :236
  → HRenderer.inst.updateLogic() → batch.draw(RenderCam)
    → CullingJob视锥剔除 → SortJob排序 → HTemplate.fillBatch → HWidget.applyBatch 填数组
  ...(稍后URP回调)...
  BeginCameraRendering(只认StageCamera.main) → HUDRenderPass.Execute → DrawMeshInstanced 一次画完

━━━ 销毁(Lua驱动) ━━━
hudBase.lua:19 template:Dispose() → 递归dispose children + 图集refCnt归还
```

## 业务层实践：部队头顶底部状态图标 (entityInfoIcon.lua)

部队头顶"底部图标列"(草丛/弩箭/高地/免战/沼泽...)在 `{sN}/module/sceneUI/entityInfoIcon.lua` 的 `clsTroopInfoHud`：
- `BOTTOM_ICON_TYPE` 枚举 + `STATE_ICON_CONFIG[type] = {path, order}` 配置(按 order 决定从左到右顺序)
- `self._bottomIcons[type] = HudImage` 存当前显示中的图标
- `createBottomIcon(type, bShow)`：`createHudImage` 创建 / `Dispose` 销毁单个图标(只管存亡，不管位置)
- `updateBottomIcons()`：布局所有图标(按 order 排序，水平居中)
- s8/s9 比 s1 多 SWAMP/JUNGLE_SPEED/CAMP_SUPPLY 三种(BOTTOM_ICON_TYPE 4/5/6)
- **多行换行布局(2026-07-30 加)**：每行 `maxPerRow=4`，超出往下换行。算法：收集免战+_bottomIcons 按 order 排序 → 按行分配(前4第一行) → 每行独立水平居中 → 换行 `y=-row*rowStep`。x 是中心点，居中 `startX=-rowWidth/2+halfW`(halfW 必须保留)
- 同文件 `clsFightIconHud:updateBottomIcons` 是战斗版另一套(posY=-95)，要换行需同步改

## 业务层实践：部队头顶技能CD图标 (entityInfoIcon.lua)

专武技能冷却图标(许褚2430/典韦61025/郭嘉2026)：生效彩色 / 冷却置灰+遮罩左→右扫减 / 结束隐藏。
- `SKILL_CD_ICON_CONF[skillType] = {icon, mask, order, imlType, effField}` 配置驱动，加英雄只改配置
- 三态机：`state = active and 1 or (cdEndTime>now and 2 or 0)` → 0 隐藏 / 1 生效(setGrey(false)+mask隐形) / 2 冷却(setGrey(true)+mask显形+timer扫光)
- 底图 HImage(createHudImage) + 遮罩 HProgressBar(createHudProgressBar)，mask.setProgress(left/total) 扫光，mask 跟随 base 同坐标(.x/.y)
- CD 值 `getSkillCdByIml(skillType, effField, imlType)`：按 imlType 在 norEff/actEff 平行数组查 cd，不写死；懒加载缓存到 `conf._cd`（getSkillCd 包装，conf 是引用全局共享）
- timer 用 `self:getTimerHander():createFreNowTimer`，hud release 自动清理（不需手动 releaseSkillCdIcons）
- troop(clsTroopInfoHud) + fight(clsFightIconHud) 两套实现，clsUI:updateSkillCdState 转发（互斥同步）
- **协议时序坑（A1 范式，通用）**：协议早于 `_troopUserNameUI` 创建（doAsyncTask 异步窗口），用"字段即缓存"——协议入口存 `entity._skillCdInfos` + apply 守卫 + doAsyncTask 补刷。对齐 onSyncForceHide。**任何"协议→头顶UI"都套此模式**，详见 session

## 踩坑 / 注意点

- **免战图标 vs 普通图标设位置方式不同(重要，会导致重叠)**：`_owner._warFreeHud` 是 lua 包装对象(clsWarFreeHud 实例，print 显示 `table:0x...`，无 getWidth/scale=nil)，设位置必须 `setXY(x,y)`；`createHudImage` 返回的是裸 `HudGui.HImage`(print 显示 `HudGui.HImage`，有 getWidth=26/scale=1)，用 `.x/.y` 直接赋字段。统一用 `.x` 会导致免战位置不生效(只改 lua 字段，图标停居中)与普通图标重叠。布局时必须按对象类型分流。原版 `updateBottomIcons` 本就区别对待(免战 setXY + 普通 .x)，合并布局算法时别漏这层。
- **bDynamic 参数被忽略**：hudBase.lua:12 传 `(getTransform(), bDynamic)` 两个参数，但 C# HTemplate 构造函数(HTemplate.cs:27)只接一个 Transform。第二个 bDynamic 被 SLua 静默丢弃，传了不报错但没效果。疑似历史遗留（动态排序可能挪到 getDynamicTemplateSort）。改HUD排序行为时是疑点，未最终确认。
- **Lua 不做世界→屏幕转换**：只通过 getTransform() 传世界 Transform，位置投影全交GPU VP矩阵。
- **HudGui 和 FGUI 共用一个相机**（StageCamera.main）：像素尺度用 StageCamera.unitsPerPixel 算，保证头顶血条和FGUI面板的"1像素"同物理尺寸。
- **Lua_HudGui_*.cs 是自动生成的**，改C#签名后要重新生成SLua绑定，不要手改这些文件。
- **改 widget 参数要看 applyBatch**：每个 widget 子类重写 applyBatch 决定填哪些数组（rect/uv/border/effect）。改渲染表现从这入手。
- **改坐标/缩放看 Hud-Image.shader vert**：fScale 距离曲线在那几个常数里。

## 改 C# 引擎代码标准工作流（SLua 绑定生成 + 引擎版本守卫）

> 适用任何 `Assets/csharp/` 改动，非 HudGui 专属。完整案例见 hudgui_2026-08-10 session。

**为什么改了 C# 必须做这两件事**：客户端 = Lua 脚本层（可热更，`SCRIPT` 版本号，现 274）+ C# 引擎层（编译进 app，`ENGINE` 版本号，现 43），两套独立版本号定义在 `base/module/config.lua`。脚本能热更、引擎不能热更（C# 进可执行文件，改它=重打包 app+商店审核+玩家重下）→ 一份最新 Lua 必然跑到旧引擎上 → 新 Lua 调旧引擎没有的 C# 方法 → 崩。所以改 C# 后：①重新生成 SLua 绑定（否则 Lua 调不到新方法）；②Lua 调用处加引擎版本守卫（否则旧引擎 app 崩，如外服旧包 41）。

**三步工作流**
1. **改 C#**（如 HProgressBar.cs 加 setReverse/reverse/applyBatch 分支）
2. **重新生成 SLua 绑定**：Unity 顶部菜单 `Slua → Custom → Clear`，清理完再 `Make`，生成 `Assets/slua/LuaObject/Custom/Lua_HudGui_HProgressBar.cs`（自动生成，勿手改）
3. **Lua 调用处加引擎版本守卫**：
   ```lua
   if GAME_CONFIG.INSTALL_VERSION.ENGINE >= 43 then  -- 43 = 新接口进入的引擎版本号(config.lua ENGINE)
       mask:setReverse(true)
   end
   ```
   - 阈值 = 这次 C# 改动进入的引擎版本号（config.lua 的 ENGINE），**不是**外服旧包版本号
   - 旧引擎跳过新调用即可（功能可降级时无需 else）
   - 项目已有几十处同款：domainLib.lua `>=40`、funclib.lua `<43`、enterGame/base.lua `>=31`

**版本号体系**：`ENGINE` 由 overlap_install.lua 在 app 整包安装时钉死到 saveData（热更不覆盖）；服务器 `srvInfo.minEngineVersion` 登录时 Login.lua:527 checkEngineVersion 比较，不够则弹框强制下新 app。守卫(兼容旧)+minEngineVersion(逼升级) 配合。

## Lua 业务层：force → clsUI 挂接 + 敌我共用（entityInfoIcon.lua）

部队头顶 UI 的业务挂接（非渲染框架本身）：
- **挂接链**：`clsForce:doAsyncTask`(force.lua:555) → `showName` → `UI_FUNCLIB.create2DComTroopPlayerName`(uifunclib.lua:1984) → `ENTITY_INFO_ICON.create` → `clsUI:New` → 存 `force._troopUserNameUI`。所有 force 无条件走（doAsyncTask 无 relation 过滤）。
- **敌我共用同一脚本**：clsUI 是所有玩家部曲（自己/委托/敌人/盟友/中立）的统一头顶 UI，靠 relation 分流颜色（RELA_TO_COLOR）和内容子集（`needShowInfoIcon`/`needShowInfoHp` 对敌人为 false → 敌人默认不显头像/HP数字）。NPC 野怪也在此文件：`args.showLevelInfo` 走 clsLevelHud，否则 clsTroopInfoHud。
- **entityInfoIcon.lua 结构**：单文件 8 类（clsHImage/clsLevelHud/clsTroopInfoHud/clsWarFreeHud/clsFightIconHud/clsHpHud/clsWuChaoResHud/clsUI），clsUI 是 facade 持有调度其它 hud。4137 行是 sceneUI 最大文件（次大 menu 1726）。评估结论：**不拆**（内聚 + 共享 local 多 + 热路径），真正 smell 是 troop/fight 两 hud 大量重复方法，抽公共 base 比拆文件有价值。

## 两套 timer 系统（跨模块通用，非 hudgui 专属）

| | 全局 LUA_TIMER | getTimerHander()（timerHandler） |
|---|---|---|
| 文件 | base/module/time/luaTimer.lua | base/module/timerHandler.lua |
| 释放 | 手动 removeCall | handler `release()` 自动清 |
| 底层 | LuaTimer.Add(C#) | 同一个（createFreTimer 内部调 LUA_TIMER.callFre） |

- 优先用 timerHandler（自动释放）；用 LUA_TIMER 必须有手动 removeCall 路径，否则泄漏。
- interval>0 时回调 dt 永远 nil（只 frameTimer interval=0 才有真 dt）。
- 详见 session `hudgui_2026-08-12_skill_cd_timer_click_hide.md`。

## HudGui visible 语义（≠ Unity SetActive）

- `setVisible(false)` 只改 flag，fillBatch 时跳过不画；对象/属性/timer 全保留，**timer 是独立模块不受影响**（隐藏的 hud 上 cd timer 仍每秒跑）。
- 类比 Unity：像 GameObject 保持 Active 但 `Renderer.enabled=false` / `CanvasRenderer.cull`，**不是 SetActive(false)**（后者停 Update/协程/物理）。
- 可见性三标志合成：`_visMask + _parentVis + _visible`（clsHudBase:updateVisible hudBase.lua:62）。

## clsUI 状态机（选中/派遣/死亡）

`externalSetPosition` 里 `bState = _ifDeadTag or _onDispatchMode or _bClick` → 三态都把位置归零到正上方（`internalSetPosition(0,0,0)`）。选中/派遣额外 `_troopIconHud._temp:setScale(1.2)`；死亡不放大。
- **选中**(onOwnerClick true)：建 troopIconHud(若无) → `visibleFightInfo(false)` 隐藏 fight 显 troop → `setScale(1.2)` → 位置正上方 → `clickTemplate` 聚焦半透明。
- **troopIconHud 与 fightIconHud 互斥**（visibleFightInfo: `troopHudVis = not vis`）。

## 相关会话
- [hudgui_2026-07-30_arch_coord_chain.md](../sessions/hudgui_2026-07-30_arch_coord_chain.md) — 架构/坐标/连接链路完整梳理（纯研究，建立模块认知）
- [hudgui_2026-07-30_bottom_icon_layout.md](../sessions/hudgui_2026-07-30_bottom_icon_layout.md) — 底部图标多行换行布局 + setXY/.x 重叠坑 + 部队状态图标(HIDE_TAG/许褚buff)数据来源调研
- [hudgui_2026-08-12_skill_cd_timer_click_hide.md](../sessions/hudgui_2026-08-12_skill_cd_timer_click_hide.md) — skill cd timer 改 timerHandler 自动释放 + 选中态隐藏 cd 图标 + 两套timer/visible语义/状态机/敌我共用
- [hudgui_2026-08-12_skill_cd_icon.md](../sessions/hudgui_2026-08-12_skill_cd_icon.md) — 技能CD图标(三态+扫光) + 协议时序坑(A1字段缓存范式) + conf._cd懒加载 + Lua表引用语义
- [hudgui_2026-08-10_hprogressbar_setreverse_engine_guard.md](../sessions/hudgui_2026-08-10_hprogressbar_setreverse_engine_guard.md) — HProgressBar 加反向填充 setReverse + 改C#三步工作流(SLua Clear/Make 生成绑定 + 引擎版本守卫) + timer 快照bug修复 + 孤立字符'3'语法错误
- [hudgui_2026-08-12_coord_pixel_vs_world.md](../sessions/hudgui_2026-08-12_coord_pixel_vs_world.md) — HUD坐标数值全是像素(非米) + Unity坐标空间全景 + 像素数据流不碰Transform + updateBottomIcons数值语义表（纯答疑）
