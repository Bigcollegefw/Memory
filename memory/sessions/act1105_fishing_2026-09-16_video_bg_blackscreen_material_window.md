---
project: act1105_fishing
date: 2026-09-16
seasons: 仅 s1（视频背景新实现与本次改动都在 s1；FGUI 材质时序结论全项目通用）
description: 钓鱼 Game 背景视频链路全景梳理 + 进 Game 偶发短黑屏根因定案（FGUI 新面板首帧整面板材质空窗口，Debug.Break 实验闭环）+ NTexture 缓存优化
related_projects:
  - project_fgui_render_material
  - project_act1105_fishing
---

# 钓鱼背景视频 Act1105 (s1) - 链路梳理 / 黑屏根因 / NTexture 缓存

## 本次任务
1. 梳理钓鱼 Game 页背景视频（`video/act1105/1001|1002|1003.mp4`）的播放逻辑，评估"渔场页预加载、进 Game 直接播"是否达成；
2. 排查实测现象：反复 渔场↔Game 进出，偶发（十几次出一两次）短黑屏——鱼竿(spine)在、竿旁背景全黑、videoManager 下视频实例都在且已加载；
3. 顺手做 NTexture 缓存优化（省进面板重帧的一次构造 + GC 垃圾）。

## 视频链路全景（s1 现码核实过）

### 四层架构
```
Lua 面板层                Lua 门面层              Lua MGR 层               C#/Unity 层
Act1105Fishery  ──┐
(预载+预播)        ├──►  VIDEO_LIB          ──►  VIDEO_PLAYER_MGR   ──►  GO_NODE_VIDEO_PLAYER
Act1105Game     ──┘     (videoLibrary.lua)       (videoPlayerMgr.lua)     (goNode/videoPlayer.lua)
(复用RT上屏)              枚举/事件/门面函数        实例表/delayRemove        封装 UnityEngine.VideoPlayer
```

### 预加载三件套（目的达成，且是"活 RT"方案）
1. **预载**：Fishery `preloadFisheryVideos`——打开渔场面板时为今天开放的渔场（≤3 槽，槽位号=渔场列表序）各建实例、`loadVideoByPath`（设 url+play，触发异步 prepare）、**预绑 1600×960 RenderTexture（幕后渲染不上屏）**。已 prepared 不重 load（重设 url 会重启 prepare）。
2. **预播**：MGR 的 prepareCompleted 回调先 `pause()+setVideoTime(0)` 再广播 `OnVideoPrepareCompleted`（videoPlayerMgr.lua:157-167），Fishery 的 OnVideoEvent hook（Fishery.lua:20-24）里重新 `playVideo` 静音循环播——保持 RT 持续有画面。
3. **复用上屏**：Game `initFisheryVideo` → `bindAndPlay`——`loader:setTexture(NTexture(video._rTexture))` 直贴已有画面的 RT，同帧显示；四分支处理所有时序（无实例自建 / prepared 直贴 / prepare 中只等事件不重 load / 兜底新建空 RT）。
- 生命周期：视频实例跟 Fishery 面板（其 ReleaseFunc removeVideo 三槽位，回主面板才销毁）；**Game 刻意不重写 ReleaseFunc**——原注释：预播设计下视频全程持续播，pause 会在循环回绕点附近留下无帧 RT，重进面板偶发黑屏（作者踩过 pause 方案的坑后定案"全程播绝不 pause/stop"）。代价：渔场/结算底下三路解码常开（功耗换零黑帧的明确取舍）。
- 跨天刷新：`refreshOnDayChange`（Fishery.lua:53-59）会重跑 preloadFisheryVideos + 拉协议。

### 赛季版本分裂（重要）
- **s1 是新实现**：槽位枚举 `ACT1105_FISHERY_BG_1/2/3`（videoLibrary.lua VIDEO 枚举表尾部）。
- **s3~s9/s1001 全是死代码**：Act1105Game.lua:171 用无后缀 `VIDEO_LIB.VIDEO.ACT1105_FISHERY_BG`——枚举表无此 key → videoId=nil → MGR 各入口静默拦截 → 视频链路整体 no-op，背景视频根本不播；且这些赛季的 Act1105Fishery 没有预载代码。若活动回流其他赛季，`initFisheryVideo` + `preloadFisheryVideos` 两段必须一起同步。

## 黑屏根因定案：FGUI 新面板首帧整面板无材质（框架级，全项目通用）

**不是视频问题**（RT 一直有画面、prepare 都完成），是 **GLoader 的渲染材质要等下一帧显示树更新才挂**：

```
帧 N（进 Game 那帧，重帧）
├─ Lua: PANEL.create → 组件树实例化 + InitFunc(含 bgLoader setTexture)
│        所有控件 MeshRenderer 材质都是 null（NGraphics 构造从不赋初始材质）
├─ FairyGUI 显示树 Update 已跑完/未覆盖新建对象 → 没人挂材质
└─ 渲染：整面板一个 mesh 都不画 → 黑（唯独 spine 正常——3D 渲染自带材质不走 FGUI 材质链）

帧 N+1 起：显示树 Update 遍历到 → 全控件材质同帧挂上 → 画面完整出现
```

**实验闭环**：InitFunc 末尾放 `UnityEngine.Debug.Break()`（Editor 下一帧自动暂停），从渔场进 Game 100% 暂停在黑屏帧——Inspector 里 GLoader 的 Materials 为空；恢复后下一帧正常。再验证任意按钮（如 btnLeft）同样材质空——**按钮与背景同病**，只是"整面板晚 1~3 帧出现"平时无感，而大面积纯黑背景在慢帧（100~300ms）拉长窗口后肉眼可见。用户实测确认"所有 FGUI 控件一视同仁，材质从 null 起步"。

**症状对号**：偶发（窗口每开面板都存在，16ms 不可见；重帧拉长才可感）/ 短黑 / 鱼竿正常（3D 链）/ 实例正常（黑的不是 RT 是"画笔没墨"）。

源码证据链（详见 [project_fgui_render_material.md](../projects/project_fgui_render_material.md)）：GLoader.cs:345-368 setTexture 只设引用+UpdateLayout 不碰材质 → NGraphics.cs:535/613-617 材质在每帧 graphics.Update 里经 MaterialManager.GetMaterial 挂 sharedMaterial → DisplayObject.cs:1675 驱动。

**修复对号（两个窗口分开治）**：
| 窗口 | 成因 | 治法 |
|------|------|------|
| 首帧隐形（本次定案） | 材质下一帧挂，Lua 侧无解 | 转场渐入（面板"从无到有"自洽）；垫底图治不了它（垫底图自身也首帧隐形） |
| prepare 未完成 | 秒进钓场视频没就绪，"等事件"分支 bgLoader 空着 | bgLoader 配默认图/恢复静态垫底图 |

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| Edit | s1/panel/activity/act1105/Act1105Fishery.lua | 预载建 RT 块内同步缓存 `video._nTexture = FairyGUI.NTexture(video._rTexture)`（与 RT 同生命周期） |
| Edit | s1/panel/activity/act1105/Act1105Game.lua | bindAndPlay 改 `loader:setTexture(video._nTexture or FairyGUI.NTexture(video._rTexture))`，无缓存现场兜底 |
| 临时(已删) | s1/panel/activity/act1105/Act1105Game.lua | 本会话排查用的 `UnityEngine.Debug.Break()` 曾放 InitFunc 末尾，验证完成后用户已删除（2026-09-16 核实现码无残留） |

## 关键决策
### 共享单个 NTexture 是安全的（论证过，非猜）
- GLoader.Dispose 对 setTexture 进来的纹理只走 FreeExternal，extGLoader 的 FreeExternal 只释放 url 加载请求 → 面板反复销毁不 Destroy 这张 NTexture；
- NTexture referenceCount==0（本项目现状）时 SetTexture 不做引用计数 → 无提前释放风险；
- 转场瞬间新旧 bgLoader 短暂共存共享同纹理也无害。
### 黑屏排查中被排除/降级的假设
- 嫌疑"loop 回绕 RT 无帧"（作者注释佐证过）降级为不必要假设——1 帧空材质+慢帧拉长已解释全部症状（奥卡姆剃刀）；
- 嫌疑"isPlaying 偶发 false → 重 load 重启 prepare"在实测场景排除（无代码路径触发）；
- "Game 面板销毁连 RT 一起销毁"排除（FairyGUI 销毁链查过，见上）。
### s9 的 ReleaseFunc（stopVideo+delayRemoveVideo）与 s1 不同
对照时勿混版本：s9 旧版还在停播+延迟销毁；s1 已整体删除该函数。曾误引 s9 版本得出"10s 缓存期重进黑窗"结论，对 s1 不成立。

## 可复用模式
- **Debug.Break 自动断点法**：`UnityEngine.Debug.Break()` SLua 已绑定（Lua_UnityEngine_Debug.cs:1009），Lua 直接调；Editor 在下一帧暂停、打包空操作。比手按 Ctrl+P 卡时机精确得多，适合"抓某帧渲染状态"类问题。挂在 loopPointReached 回调（`video:setLoopCallback`，底层 `+=` 追加不覆盖 MGR 回调）可自动卡回绕点。
- **视频日志开关**：videoLibrary.lua:1 `bShowLog = true` → MGR 打 Create/Prepare completed/Play Finish/Remove。注意 setFinishCallback 也挂在 loopPointReached 上——循环视频每次回绕都触发"OnVideoFinish"。
- **回绕竞态类问题的对照排查**：排除 Editor 失焦（onEnterBackground 会自动 pause 全部视频，videoPlayerMgr.lua:37-56）等环境变量再下结论。

## 注意事项
- `loadVideoByPath` = 设 url+play()，**重复调用会重启 prepare**——预载代码全靠 `isVideoPrepared`/`isPlaying` 守卫防重。
- isPlaying 语义：load 后 play 请求已让 isPlaying=true（prepare 完成前）——Game 的"prepare 中"分支判据。
- 静态渔场底图 n21/n71/n70（bgFishery 控制器三选一）**已被设置为不可见**（用户改的，配合隐藏后 SCENE_FX_MEMBERS 只剩 bgLoader/n67/lineGraph）——首帧隐形窗口因此直接见底变黑屏，这是本次问题被暴露的前提。
- MGR 层 create 可传 `{autoPlay=true}`；delayRemoveVideo 默认 10s。
- base 层 videoPlayer.lua 的 `setVideoTargetTextureByLoader` 里也有一处 `FairyGUI.NTexture(rTexture)` 现场新建——**刻意没动**（全项目视频共用路径，影响面大；钓鱼 NTexture 缓存模式若要全项目推广需单独评估）。

## 关联文件
| 角色 | 路径 |
|------|------|
| 直接修改 | Assets/StreamingAssets/script/s1/panel/activity/act1105/Act1105Game.lua |
| 直接修改 | Assets/StreamingAssets/script/s1/panel/activity/act1105/Act1105Fishery.lua |
| 视频门面 | Assets/StreamingAssets/script/base/module/videoLibrary.lua |
| 视频 MGR | Assets/StreamingAssets/script/base/module/videoPlayerMgr.lua |
| 播放器封装 | Assets/StreamingAssets/script/base/module/node/goNode/videoPlayer.lua |
| FGUI 材质链 | Assets/FairyGUI/Scripts/Core/NGraphics.cs · UI/GLoader.cs · Core/DisplayObject.cs · Extensions/Loader/extGLoader.cs |
| FGUI 层级 | .claude/fgui_hierarchy/Act1105.md（Game v7rf3a 组件树） |
