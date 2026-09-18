---
project: hero_attr
date: 2026-07-10
seasons: s1~s9+s1001 通用
description: Talk 配音字段从 HeroBase 配置到 Wwise 播放的完整链路，以及生成器对空字段的兼容性分析
related_projects:
  - project_hero_attr
---

# 英雄配音 (全赛季通用) - Talk 字段加载链路

## 本次任务
探究 HeroBase.lua 中 `Talk = [=[zhaoyun]=]` 字段如何加载出武将配音资源，以及策划在 Excel 不填时是否会报错。

## 改动文件
无改动，纯分析。

## Talk 字段完整调用链

```
HeroBase.lua 配置表                  HeroCamp.lua:playHeroVoice()
┌──────────────────────┐         ┌─────────────────────────────────────┐
│ Talk = "zhaoyun"     │────────>│ 1. createVoice(5100)                │
│ (策划配置的配音标识)   │         │ 2. getHeroTalk() → "zhaoyun"        │
└──────────────────────┘         │ 3. setSwitch("wujiang_talk",       │
                                           "zhaoyun")                 │
                                 │ 4. play("Play_wujiang_talk")       │
                                 └──────────────┬──────────────────────┘
                                                │
                                   ┌────────────▼──────────────────────┐
                                   │ Wwise 音频引擎                      │
                                   │ Switch Container: "wujiang_talk"   │
                                   │  ├─ Switch: "zhaoyun" → 赵云配音   │
                                   │  ├─ Switch: "lvbu"   → 吕布配音    │
                                   │  └─ ...                           │
                                   │ Event "Play_wujiang_talk" 触发     │
                                   │ 当前 Switch="zhaoyun" → 播放赵云语音 │
                                   └───────────────────────────────────┘
```

### 第1步: 配置数据 (HeroBase.lua)
```lua
-- autocode/HeroBase.lua:54
[ 1001 ] = {
    Talk = [=[zhaoyun]=],   -- 策划配置的 Wwise Switch 标识符
    ...
}
```

### 第2步: Getter 函数 (HeroBase.lua:5433-5435)
```lua
function getHeroTalk(heroType)
    local info = getHeroInfoByType(heroType)  -- 从 allHeroTbl 查表
    return info.Talk
end
```

### 第3步: 调用方 — HeroCamp (面板) (HeroCamp.lua:342-360)
```lua
function clsPanel:playHeroVoice(heroType)
    self._heroAudio = WWISE_MANAGER.getInstance():createVoice(5100)
    local talk = DATA_HERO_BASE.getHeroTalk(heroType)  -- "zhaoyun"
    if not talk then return end  -- nil 拦截
    self._heroAudio:setSwitch("wujiang_talk", talk)
    local event = DATA_SOUND.getSoundEventNameById(5100)  -- "Play_wujiang_talk"
    self._heroAudio:play(event)
end
```

### 第4步: Sound Event 定义 (Sound.lua:4235-4240)
```lua
[ 5100 ] = {
    Comment: 武将配音总开关
    EventName = [=[Play_wujiang_talk]=],
}
```

### 第5步: Wwise 底层 API (wwiseAudio.lua)
```lua
function clsAudio:setSwitch(group, switchState)
    Wwise.AkSoundEngine.SetSwitch("wujiang_talk", "zhaoyun", self._go)
end

function clsAudio:play(event, startTimeInSeconds)
    SoundbankMgr.ensureSoundBank(event)  -- 确保 SoundBank 已加载
    self._eventId = Wwise.AkSoundEngine.PostEvent("Play_wujiang_talk", self._go, ...)
end
```

### 第6步: Wwise 音频引擎内部
Talk 字段值（如 "zhaoyun"）不是文件路径，而是 **Wwise Switch Group 中的 Switch 标识符**。`Play_wujiang_talk` Event 关联到一个 Switch Container，根据当前激活的 Switch 值选择播放对应子音频。实际音频文件路径和 SoundBank 打包都在 Wwise 工程中配置，Lua 代码不直接接触音频文件。

### 额外使用场景
- [recruitScene.lua:173-184](Assets/StreamingAssets/script/s9/module/panelScene/recruitScene.lua#L173-L184) — 招募界面播放武将台词，同样 `setSwitch("wujiang_talk", talk)`
- [MysticDoorChooseHeroAnim.lua:130](Assets/StreamingAssets/script/s9/panel/mysticDoor/MysticDoorChooseHeroAnim.lua#L130) — 神秘门选择英雄动画使用 `getBelongHeroTalkSound(belong)` 获取阵营 Talk

## 关键决策

### Talk 字段为空时的兼容性
- **现有保护**: 两个调用方（HeroCamp、recruitScene）都有 `if not talk then return end`，nil 会被拦截
- **代码生成器行为**: Excel 为空时，生成器**跳过字段不输出** → 表中无 Talk key → `info.Talk = nil` → 拦截生效
- **证据**: HeroBase.lua 中 `AppearSound2` 只出现 3 次（皮肤英雄才有），其余英雄直接没有这一行；HeroBase.lua 全文 0 个 `[=[]=]` 空字符串
- **结论**: 策划不填即可，不需要特殊处理

### 空字符串 vs nil 的风险点
Lua 中 `""`（空字符串）是 truthy，`if not ""` = `false`，不会提前 return。如果生成器输出 `Talk = [=[]=]`，代码会继续执行 `setSwitch("wujiang_talk", "")`。虽然大概率 Wwise 会静默失败（不出声），但不如 nil 路径干净。目前 HeroBase.lua 中无此情况。

## 可复用模式

### Wwise Switch 音频播放模式
项目中使用 Wwise Switch Container 管理不同武将的配音：
- `createVoice(soundId)` → 创建 Voice 类型音频对象
- `setSwitch(groupName, switchValue)` → 切换 Wwise Switch Group
- `play(eventName)` → 触发 Event 播放

### 字符串字段的空值兼容模式
对 may-nil 字段使用时，Lua 中用 `if not value then return end` 同时兼容 nil 和空字符串（在需要拦截空字符串的场景下，`not` 对 `""` 返回 false，这点需要注意）。

## 关联文件
| 角色 | 路径 |
|------|------|
| 配置数据 | [HeroBase.lua](Assets/StreamingAssets/script/autocode/HeroBase.lua) |
| 语音播放 | [HeroCamp.lua](Assets/StreamingAssets/script/s*/panel/hero/HeroCamp.lua) |
| 招募语音 | [recruitScene.lua](Assets/StreamingAssets/script/s*/module/panelScene/recruitScene.lua) |
| Sound ID 表 | [Sound.lua](Assets/StreamingAssets/script/autocode/Sound.lua) |
| Wwise 管理器 | [wwiseManager.lua](Assets/StreamingAssets/script/base/module/sound/wwiseManager.lua) |
| Wwise 音频对象 | [wwiseAudio.lua](Assets/StreamingAssets/script/base/module/sound/wwiseAudio.lua) |
