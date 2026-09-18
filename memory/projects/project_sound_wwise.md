---
project: sound_wwise
description: Wwise 音效系统：新旧双管理器辨析、playEffectById 事件名驱动接入法、循环句柄管理模式、Sound 配置表结构
---

# 音频系统 Wwise (全赛季通用)

> 2026-09-18 建立，来自 Act1105 钓鱼音效接入（[act1105_fishing_2026-09-18_sound_effects.md](../sessions/act1105_fishing_2026-09-18_sound_effects.md)）。

## 新旧双管理器（最容易踩的坑）

| | WWISE_MANAGER（生产主路） | SOUND_MANAGER（legacy 回退） |
|---|---|---|
| 文件 | base/module/sound/wwiseManager.lua | base/module/sound/soundManager.lua |
| 驱动 | **Wwise 事件名**（EventName 字段，`getSoundEventNameById`） | 音频文件路径（ResName 字段，`getSoundFnById`；fn=nil 直接 return 不播） |
| 播放 | `playEffectById(id, worldPos?, startTimeInSeconds?)` | 同名 API，内部 Wwise 关闭时被 WWISE_MANAGER 转发调用 |
| 循环 | Wwise 事件内部决定，客户端句柄 release 即停 | 依赖表里 IsLoop=1 字段 |

- 代码一律调 `WWISE_MANAGER.getInstance():playEffectById(id)`，`FUNCLIB.isWwiseOpen()` 关闭时它自动转发 SOUND_MANAGER（透明回退）
- muteEffectTag 开着时 playEffectById 返回 nil——循环句柄变量天然为 nil，stop 逻辑无需判空

## 接入流程（新活动/新面板）

1. **读规格**：`autocode/Sound.lua` 搜功能关键词，每条的 **Comment 字段就是策划写的触发时机规格**（含"忽略不用接"这类备注）
2. **一次性音效**：`WWISE_MANAGER.getInstance():playEffectById(id)`（全项目标准用法，面板里 WWISE_MANAGER 是全局不用 require）
3. **循环音效**：句柄存 `self._xxxAudio`，到点 `WWISE_MANAGER.getInstance():releaseAudio(audio)`（内部带 clsObject.isValid 检查）。生产参考：s1001 yanwuForce.lua:40-94（行军循环）
4. 也有按 soundId 停的 API：`releaseEffectById(soundId)`（遍历 effect 表释放第一个同 id 的，同 id 多实例时不可靠，优先句柄）

## Sound.lua 表结构要点

- 顶层 `[1]/[2]/[3]` 分组（music/effect/voice 类），访问器统一扁平化到 soundTbl，**查 ID 不用管分组**
- 常见字段：Comment（规格）/ EventName（Wwise 事件）/ ResName（legacy 路径，多数条目没有，不影响 Wwise 路径）/ IsLoop（legacy）/ PauseOther / State（场景 BGM 用）
- 表是 autocode 生成的（Excel 导出），EventName 带尾部换行=策划填表带回车，实测不响找策划清表，代码不改
- 访问器在文件尾：getSoundConfById / getSoundEventNameById / getSoundLoopById / getSoundPauseById 等

## 循环音效生命周期设计模式

- **起播点**：进面板 InitFunc / 状态进入函数
- **停止点逐处覆盖**：状态终点（gameOver 类）/ 暂停 / 面板 ReleaseFunc 兜底（面板基类销毁链：close/closeImmediate → release → onRelease → ReleaseFunc，[base.lua:682](../../../../../Assets/StreamingAssets/script/base/module/fairyGUI/panel/base.lua)）
- InitFunc 里起播前先防御性 stop 旧句柄（防面板实例复用重 Init 叠播）
- 详见钓鱼 session 的"循环音效句柄管理"与三件套代码

## clsAudio 生命周期原理：一次性自动销毁 vs 循环手动停（什么时候要存句柄）

| | 一次性音效 | 循环音效 |
|---|---|---|
| 存句柄？ | 不存，返回值直接扔 | 必须存（如 `self._xxxAudio`） |
| 谁负责结束 | 播完回调自动 release | 调用方在正确时机手动 stop |
| 不管它会怎样 | 无事发生 | 永远响 + 池化 GO 永不归还 |

- **机制**（wwiseAudio.lua:122-160）：`PostEvent` 第 4参挂完成回调，事件自然播完引擎回 cbType==1（end of event）→ 非 `_loop` 非 `_persistent` → `self:release()` 自毁（StopAll + GO 归池 + 从 `_effectTbl` 移除）。循环音效在 Wwise 事件内部无限循环，end of event **永不触发**，自动销毁失效——这就是循环必须存句柄的根因
- **一个 clsAudio 同时只挂一个事件**（`_eventId` 单值，PostEvent 覆盖旧值）→ 多条并行循环各需一个实例一个字段
- **clsAudio 内部结构**：`_go` = WWISE_GO_POOL.fetch() 的池化空物体（RegisterGameObj 注册为 Wwise 发声体/Emitter，**不是 AudioSource**）；`_eventId` = PostEvent 返回的 playingID（stop 走 StopPlayingID）；音量走 SetGameObjectOutputBusVolume（Wwise 总线），非 AudioSource.volume
- **GO 归池延迟 1s**（wwiseGoPool.lua unfetch，给 Wwise 底层释放资源时间）；LRU 池上限 10，淘汰时 StopAll + UnregisterGameObj + Destroy
- 真"播放器"（解码/混音/声部管理）在 AkSoundEngine C++ 内部，Unity 侧只有事件投递入口——与 legacy SOUND_MANAGER 的 AudioSource 池是两套世界观，面试/新人讲解常被问到
