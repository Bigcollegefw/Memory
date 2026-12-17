---
name: feedback
description: 用户反馈、指导原则与注意事项
type: feedback
---

# 协作反馈与指导

## 已验证有效的做法
- 向用户解释代码关联时，提供完整的调用链（如State→FGUI组件→渲染函数→数据源）
- 在修改代码前，先确认修改的具体位置和原因
- 代码注释要详细，变量/方法名前加注释解释，标注学习顺序
- 不改变原有代码，只在代码块之前插入注释块

## 需避免的做法
- 不要用 Write 工具整体重写文件，会丢失原有格式和内容
- 正确做法：用 Edit 工具对特定段落插入注释
- 贴图替换方式：MeshRenderer 的 _Texture 属性指向预渲染图片，换贴图即换文字
- 共用存档key会导致各模块状态互相影响（如s3~s5共用savedialogue）
- 不要主动往 `C:\Users\xiang.liu1\.claude\projects\` 下的 Claude Code 系统记忆目录写记忆（改 MEMORY.md 索引或新建 .md 都不要）
  - 原因：用户以项目根目录 `.claude/MEMORY.md` 这一套为主记忆目录，系统记忆目录的内容不受用户掌控
  - 正确做法：任务做完不主动写任何记忆文件；用户输入 `/summarize-session` 时再按 skill 落盘到 `.claude/memory/`
- 记忆（session / project）只记代码的最新现状：被后续改动取代的旧做法直接删，不写「首版 / 已取代 / 原写法」这类新旧对照
  - 原因：旧改动已经不存在，留着只会让读的人去分辨哪条有效
  - 正确做法：`/summarize-session` 重读代码后按现状写；发现既有记忆过时就原地改成现状，不在后面追加勘误

## FGUI组件模式
- `initCombox(self, {"btnMerit"}, conf)` — 传字符串路径而非comBox变量
  - 原因：initCombox内部会用getWidgetChild查找组件，传comBox会类型不匹配
- 列表项渲染统一使用`item:setControllerIndex("backGround", USER_TYPE.other)`

## 预留机制模式
- 下拉框配置结构：
```lua
local conf = {
    [1] = { title = LANGUAGE.getStringById(xxx), value = xxx, touchFunc = "xxx" },
    ...
}
UI_FUNCLIB.initCombox(self, {"btnName"}, conf)
```