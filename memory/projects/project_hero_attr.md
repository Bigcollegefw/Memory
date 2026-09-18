---
project: hero_attr
seasons: s1~s1001 通用
---

# 英雄属性 (全赛季通用)

## 核心文件

| 角色 | 路径 |
|------|------|
| 配置数据 | [autocode/HeroBase.lua](Assets/StreamingAssets/script/autocode/HeroBase.lua) |
| 数据访问 | `DATA_HERO_BASE = require("autocode/HeroBase")` |

## HeroBase 常用 Getter

```lua
DATA_HERO_BASE.getHeroTalk(heroType)         -- 配音 Switch 名 (如 "zhaoyun")
DATA_HERO_BASE.getHeroAppearSound(heroType)  -- 出场音效 Switch 名
DATA_HERO_BASE.getHeroActionSound(heroType)  -- 点击音效 Switch 名
DATA_HERO_BASE.getHeroBGM(heroType)          -- 背景音乐 ID
DATA_HERO_BASE.getHeroInfoByType(heroType)   -- 返回完整 Hero 配置表
```

## 配音系统架构

Talk/AppearSound/ActionSound 的值（如 `"zhaoyun"`）是 **Wwise Switch 标识符**，不是文件路径。通过以下流程播放：

1. `WWISE_MANAGER:createVoice(soundId)` 创建 Voice 音频对象
2. `audio:setSwitch(groupName, switchValue)` 设置 Wwise Switch Group
3. `audio:play(eventName)` 触发 Wwise Event
4. Wwise 引擎根据 Switch 值选择实际音频资源播放

## 相关会话
- [hero_attr_2026-07-10_talk_voice_chain.md](.claude/memory/sessions/hero_attr_2026-07-10_talk_voice_chain.md) — Talk 字段完整加载链路 + 空字段兼容性分析
