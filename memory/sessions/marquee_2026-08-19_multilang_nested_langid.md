---
project: marquee
date: 2026-08-19
seasons: s1~s9 + s1001 通用
description: 跑马灯多语言改造定案——服务端 msg 改嵌套 langId 结构，复用 getLanguageFmtDataByTbl 现成递归，客户端零改动
related_projects:
  - project_hero
  - project_marquee
---

# 跑马灯多语言 (s1~s9 + s1001) - 嵌套 langId 结构方案

## 本次任务
跑马灯多语言改为客户端读取：服务端下发 msg 从「拼好的名字字符串」改为「嵌套 langId 结构」，客户端利用 `getLanguageFmtDataByTbl` 现成的嵌套递归机制解析，模板与名字同步切语言。**最终客户端零改动，落点全在服务端数据结构**。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改后回滚 | `base/module/notification/clsBanner.lua` | 过程中实现过 adjustMarqueeArgs 特判方案，被导师否决后回滚，最终无净改动 |

## 关键决策

### 参数本地化放数据结构，不做客户端特判
- **选了**: 服务端嵌套结构 `{模板langId, "玩家名", {名字langId}}`，客户端零改动
- **原因**: `getLanguageFmtDataByTbl` 的 `formatLanTbl`（s*/common/func.lua:420-426）遍历参数时，`type(x)=="table"` 的元素会**递归解析**（取首元素当 langId → getStringById → format 成字符串），机制现成；数据自描述，新增播报类型无需改客户端发版
- **没选**: 客户端 `adjustMarqueeArgs` 按 langId 硬编码分支转换（导师否决：哪个参数要翻译的知识应记在数据里而非客户端代码，且每加一种跑马灯都要发版）

### 武将播报嵌套里必须是武将名 langId，不能嵌 heroType 原值
- **事实**: 嵌套递归查的是 Language 文案表；heroType 是 HeroBase 表主键，两个 ID 空间不同。`getStringById` 查不到返回 `""`（autocode/Language/CN.lua:21），嵌 heroType 原值会显示空白名
- **落地**: 武将那条由**服务端**查自己的 HeroBase 配置取 `Name` 字段（即 langId，参考客户端用法 Gift1019.lua:90 `setTextById(heroBaseInfo.Name)`）放进嵌套；兵书/技能名 langId 直接嵌（如 50105705="洞幽烛微"，CN/5.lua:6017）

## 可复用模式

### 服务端 msg 结构（多语言版，已验证可解析）
```
do local ret={[1]=35022,[2]="唐佩",[3]={[1]=50105705}} return ret end
  data[1]=35022  模板"恭喜%s获得了兵书%s"（Language/CN/3.lua）
  data[2]="唐佩" 玩家名（纯文本，不翻译）
  data[3]={50105705} 嵌套名字 langId → 递归 getStringById → "洞幽烛微"
  → 显示「恭喜唐佩获得了兵书洞幽烛微」
```
- `{[1]=x}` 与 `{x}` 等价；外层 `[1][2][3]` 显式 key 不影响 ipairs 遍历
- 需要翻译的参数包一层 table，纯文本参数直接放——数据自己标记自己

### 跑马灯完整调用链
```
for_maker.c_marquee_notify(notifyId, msg)      notificationMgr.lua:303
  → onGetMarqueeNotify → addnotify(_notifyList，按 Notice 表 Priority 排序)
  → startNotify → genClsNotify → clsBanner:New
  → clsBanner:__init__
      unserialize(msg)    loadstring + setfenv 空环境执行（common/func.lua:152）
      getLanguageFmtDataByTbl(data)            common/func.lua:415
  → initContent → setText 滚动显示
```

### c_marquee_notify vs c_marquee_bg_notify
| 维度 | c_marquee_notify | c_marquee_bg_notify |
|---|---|---|
| 入参 | (notifyId, msg) | (msg, startTime, endTime) |
| msg 格式 | langId 模板+参数 | **纯文本**（clsBgBanner `_msg=oci.msg`，不走模板/不反序列化） |
| 队列 | _notifyList | _bgNotifyList（优先；到 startTime 才播；时间重叠互踢） |
| 配置 | 查 Notice 表 Priority/RepeatNum/Interrupt | 无 notifyId 不查 |
| 播完条件 | repeatNum 减到 0 | endTime 过期，期间循环 |
| 渲染类 | clsBanner | clsBgBanner（继承 clsBanner） |

## 注意事项
- `getLanguageFmtDataByTbl` 每赛季一份（s1~s9+s1001 各自 common/func.lua:415，结构一致），改它需全赛季同步；本次零改动无此问题
- `langData.Order` 分支在客户端是**死代码**：CN.lua 聚合只存 {Module, Txt}，getStringById 返回 Txt 字符串，不可能有 .Order（疑似服务端同款函数遗留）
- Language 分段规律（CN/ 为例）：3.lua=3xxxx 五位（模板/界面文案）、4.lua=4xxxx 五位（武将/道具名）、5.lua=5xxxxxxxx **八位**（技能名段，与 Skill 表 ID 同构）——八位数也是合法 langId，勿误判为配置表 ID
- "猛志慑敌"名字 langId 有两个：42046（CN/4.lua:545）、43045（CN/4.lua:698），同名不同条目
- clsBanner 里 1008/1009/1010/1018/1019/1020 有 notifyId 特判分支（活动播报带图标富排版），1002 等普通播报走通用模板分支
- Lua 的 table 构造式不能独立成句——把 `{35021, {nameLangId}}` 当备忘贴进 .lua 会语法错误（本次踩过，已清理）
- 嵌套名字文案若本身含 `%` 字符，递归 `string.format(Txt)` 会报错（现有机制固有限制，名字类文案一般不含）

## 关联文件
| 角色 | 路径 |
|------|------|
| 协议入口 | `base/module/notification/notificationMgr.lua` |
| 渲染类(普通) | `base/module/notification/clsBanner.lua` |
| 渲染类(bg) | `base/module/notification/clsBgBanner.lua` |
| 基类(滚动/渐隐) | `base/module/notification/clsNormal.lua` |
| 语言格式化 | `s*/common/func.lua`（getLanguageFmtDataByTbl:415 / unserialize:152 / getLanguageFmtData:447） |
| 语言模块 | `base/module/language/language.lua`（getStringById:152 / formatByOrder:124） |
| Language 聚合 | `autocode/Language/CN.lua`（分段加载 + getStringById） |
| 公告配置 | DATA_NOTICE → `autocode/Notice.lua` |
| 聊天同源 | `s*/module/chat/chatMessage.lua` 也引用 DATA_NOTICE（同套语言格式化体系） |
