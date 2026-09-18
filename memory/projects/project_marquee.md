---
name: project_marquee
description: 跑马灯/公告 notification 模块：两类协议、渲染类层级、msg 模板格式化与嵌套 langId 多语言机制、Language 表体系 (s1~s9 + s1001 通用)
type: project
---

# 跑马灯/公告 notification (s1~s9 + s1001 通用)

## 架构

```
notificationMgr.lua (单例 clsMgr，两个协议入口)
  ├ for_maker.c_marquee_notify(notifyId, msg)     即时事件跑马灯
  │    → onGetMarqueeNotify → _notifyList（按 Notice 表 Priority 排序）
  └ for_maker.c_marquee_bg_notify(msg, start, end) 定时背景公告
       → onGetBgMarqueeNotify → _bgNotifyList（到 startTime 才播，时间重叠互踢）

渲染类层级（base/module/notification/）:
clsNormal (基类: 滚动文字 rollText/渐隐 fadeInBg/时间判断)
  ├ clsBanner   普通跑马灯（msg 反序列化 + langId 模板格式化）
  │    └ clsBgBanner  bg 公告（msg 纯文本直接显示，不走模板）
  └ clsInform   （getLanguageFmtData 兼容两种格式，当前未挂 run）
调度: getNextNotify 先查 bg 队列（到点优先插播 startNotifyImmediately），再普通队列
```

## msg 格式化链路（普通跑马灯）

```
msg 字符串 "do local ret={...} return ret end"
  → COMMON_FUNC.unserialize                loadstring + setfenv 空环境（common/func.lua:152）
  → data table：data[1]=模板langId，data[2..n]=参数
  → COMMON_FUNC.getLanguageFmtDataByTbl(data)   （common/func.lua:415）
      remove data[1] 当 langId → getStringById 取模板 → string.format 填参
```

### 嵌套 langId 多语言机制（核心）
`formatLanTbl` 遍历参数时，`type(x)=="table"` 的元素**递归解析**：取其首元素当 langId → getStringById → format 成字符串，再当外层参数填入。

```
{35022, "唐佩", {50105705}}
  → 「恭喜唐佩获得了兵书洞幽烛微」
```
- **需要翻译的参数包一层 table（放名字 langId），纯文本直接放**——数据自描述，客户端零特判
- 武将播报嵌套里放**武将名 langId**（HeroBase.Name），不能放 heroType 原值（Language 表查不到返回 ""）
- 结论：多语言改造优先调服务端数据结构，不动客户端

## Language 表体系

| 角色 | 路径 | 说明 |
|---|---|---|
| 分段数据 | `autocode/Language/{CN|EN|VI|KR|TH|JP|ZH}/{N}.lua` | 按语言分目录、按 id 段分文件 |
| 聚合器 | `autocode/Language/CN.lua` 等 | 加载分段 → allData[k]={Module,Txt}，getStringById 返回 **Txt 字符串**，查不到返回 "" |
| 访问层 | `base/module/language/language.lua` | getStringById:152（带参走 formatByOrder:124 支持位序符 %1$s）、getConf 按当前语言选文件 |

### langId 分段规律
- 3.lua = 3xxxx 五位：模板/界面文案（如 35021"恭喜%s获得了武将%s"、35022"恭喜%s获得了兵书%s"）
- 4.lua = 4xxxx 五位：武将/道具名（"猛志慑敌"= 42046 / 43045 两条同名）
- 5.lua = 5xxxxxxxx 八位：技能名段，与 Skill 表 ID 同构（50105705="洞幽烛微"）

## 关键函数索引

| 函数 | 位置 | 用途 |
|---|---|---|
| getLanguageFmtDataByTbl(tbl, adjustArgsFunc) | s*/common/func.lua:415 | langId 模板格式化，支持嵌套 table 递归；第二参 adjustArgsFunc 可调参数（本项目基本不用，多语言靠嵌套结构） |
| getLanguageFmtData(str) | s*/common/func.lua:447 | 兼容版：`do local ret` 开头走模板，否则当纯文本 |
| unserialize(str) | s*/common/func.lua:152 | loadstring 执行 msg 字符串得 table |
| getStringById(id, ...) | base/module/language/language.lua:152 | 取当前语言文案，带参则 formatByOrder |
| DATA_NOTICE.getNoticeInfo / GetNoticeKind / getNoticeRepeatNum | autocode/Notice.lua | notifyId → Priority/Kind/RepeatNum/ControllerIndex |

## 注意事项
- `getLanguageFmtDataByTbl` 每赛季一份，改它需全赛季同步
- `langData.Order` 分支客户端是死代码（Language 表无 Order 字段）
- clsBanner 的 1008/1009/1010/1018/1019/1020 notifyId 走活动特判分支（图标富排版），1002 等走通用模板分支
- bg 公告（c_marquee_bg_notify）msg 是纯文本，不参与模板/多语言这套

## 相关会话
- [marquee_2026-08-19_multilang_nested_langid.md](../sessions/marquee_2026-08-19_multilang_nested_langid.md) — 多语言改造定案：服务端嵌套 langId 结构 + 客户端零改动（adjustMarqueeArgs 特判被否）
