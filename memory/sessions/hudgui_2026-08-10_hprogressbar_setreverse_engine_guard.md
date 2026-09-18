---
project: hudgui
date: 2026-08-10
seasons: s8（Lua 调用点）；HudGui 框架/改C#工作流/版本守卫全赛季通用
description: HProgressBar 加反向填充 setReverse + 改C#三步工作流(SLua绑定生成+引擎版本守卫) + timer快照bug修复
related_projects:
  - project_hudgui
---

# HudGui HProgressBar setReverse 反向填充 (s8) — 改 C# 引擎代码完整工作流

## 本次任务

给 HudGui 自研进度条 `HProgressBar` 增加**反向填充**能力（技能 CD 遮罩用）。C# 侧接口（`reverse` 字段 / `setReverse()` / `applyBatch` reverse 分支）由用户此前已改好。本会话完成：
1. Lua 调用处加**引擎版本守卫**（外服旧包引擎 41 没有 setReverse，直接调会崩）
2. 顺带发现并修复同区域两处 **timer 快照 bug** + 一个误输入的语法错误
3. 摸清"改 C# → SLua 绑定生成 → Lua 版本守卫"完整工作流并沉淀

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改(C#，此前已完成) | Assets/csharp/external/HudGui/HProgressBar.cs | 加 `public bool reverse` + `setReverse(bool r)` + applyBatch reverse 分支（正向 `rectX=...-w*(1-p)*0.5`，反向 `rectX=...+w*(1-p)*0.5`，UV 同步镜像）|
| **Unity 操作** | 顶部菜单 `Slua → Custom → Clear`，清完再 `Make` | 重新生成 `Assets/slua/LuaObject/Custom/Lua_HudGui_HProgressBar.cs`（自动生成，勿手改）。**不生成则 Lua 调不到新方法** |
| 改(守卫) | s8/module/sceneUI/entityInfoIcon.lua:599-601 | `clsTroopInfoHud:createSkillCdIcon` 加 `if ENGINE>=43 then mask:setReverse(true) end` |
| 改(守卫) | 同文件:2813-2815 | `clsFightIconHud:createSkillCdIcon` 同上（两处文本完全相同，用 replace_all 一次改）|
| 修复 | 同文件:580 / 2794 | timer 回调 `cdEndTime - now`（快照，倒计时不走）→ `cdEndTime - SERVER_TIME.getCurrServerTime()`（动态）|
| 修复 | 同文件:2822 | 删除误输入的孤立字符 `3`（裸数字当语句 → `unexpected symbol near '3'` → 整个文件加载失败）|

## 关键决策

### 1. 为什么改了 C# 必须加引擎版本守卫（核心原理）
- 客户端 = **Lua 脚本层**（可热更，`SCRIPT` 版本号，现 274）+ **C# 引擎层**（编译进 app，`ENGINE` 版本号，现 43）。两套独立版本号定义在 [base/module/config.lua](../../../../Assets/StreamingAssets/script/base/module/config.lua)。
- 脚本能热更、引擎不能热更（C# 编译进可执行文件，改它 = 重打包 app + 商店审核 + 玩家重下；iOS 禁下发可执行码）→ **一份最新 Lua 必然跑到旧引擎上**。
- 新 Lua 调旧引擎里没有的 C# 方法 → `attempt to call a nil value` → 崩。
- 外服旧包引擎 41（< 43），其 `HudGui.HProgressBar` 没有 setReverse → 必须挡住。

### 2. 阈值填 43（"以最新版本为准"）
- 阈值 = **这次 C# 改动进入的引擎版本号** = `config.lua` 的 `ENGINE = 43`（项目 funclib.lua:3672 已有同款 `< 43`，印证 43 是当前分界线）。
- **不是**外服旧包的 41。外服 41 是被顺便保护的对象。导师发的范例图 `translateText` 用的也是 `< 43`。

### 3. 守卫用 `>= 43` 包住新调用（不写 else）
- 旧引擎跳过 `setReverse` 即可，mask 按正向填充——技能 CD 倒计时逻辑（`setProgress`）不受影响，只是遮罩进度方向视觉不同，功能正常，可接受降级。
- 导师图的 `translateText` 用 `< ... else` 是因旧分支还有副作用逻辑要执行；本处旧分支无事可做，`>=` 包住更简洁。

### 4. createFreNowTimer vs createFreTimer（timer 改动）
- 查 [base/module/timerHandler.lua:18-33](../../../../Assets/StreamingAssets/script/base/module/timerHandler.lua)：两者都**每秒重复**调用，区别只在第一次——`createFreTimer`(`callFre`)等一个 duration 才首触发；`createFreNowTimer`(`callFreNow`)**立即**首触发。用 NowTimer 让 mask 一显示就有正确进度，体验更好。

### 5. timer 快照 bug 根因
- `now` 在函数开头 `local now = SERVER_TIME.getCurrServerTime()` 取的是**创建 timer 那一刻的快照**，作为闭包 upvalue 被捕获，值固定。
- 回调里 `left = cdEndTime - now` 每次算出同一个值 → 进度条卡住不动 + `left<=0` 永不成立 → CD 到点 icon 不消失。
- 修复：回调用 `SERVER_TIME.getCurrServerTime()` 每次现取。`now` 本身保留（state 判定仍用它，不是废变量）。

## 可复用模式

### 改 C# 引擎代码标准三步工作流（适用任何 Assets/csharp/ 改动）
1. **改 C#**（HProgressBar.cs 加字段/方法/applyBatch 分支）
2. **重新生成 SLua 绑定**：Unity 顶部 `Slua → Custom → Clear` → 清完 `Make` → 生成 `Lua_HudGui_HProgressBar.cs`
3. **Lua 调用处加引擎版本守卫**（见下）

### 引擎版本守卫模板
```lua
if GAME_CONFIG.INSTALL_VERSION.ENGINE >= <新接口进入的引擎版本号> then
    obj:newMethod(...)   -- 只有够新的引擎才有
end
-- 旧引擎走兼容/降级逻辑（功能可接受降级时直接跳过即可）
```
- 阈值取 `config.lua` 的 `ENGINE` 当前值；项目已有几十处同款（domainLib.lua `>=40`、funclib.lua `<43`、enterGame/base.lua `>=31` 等）
- 多处相同调用点用 Edit `replace_all` 一次改（本次两处 createSkillCdIcon 文本完全相同）

### 版本号体系（判断"引擎够不够新"的依据）
- `GAME_CONFIG.INSTALL_VERSION.ENGINE` / `.SCRIPT`：定义在 config.lua，app 整包安装时由 [overlap_install.lua](../../../../Assets/StreamingAssets/script/base/module/client_repair/overlap_install.lua) 钉死到 saveData，热更不覆盖 ENGINE
- 服务器 `srvInfo.minEngineVersion`：登录时 [Login.lua:527 checkEngineVersion](../../../../Assets/StreamingAssets/script/base/panel/login/Login.lua) 比较，玩家 ENGINE 不够 → `PATCH.showOpenDownloadUrlConfirm()` 强制下新 app
- **守卫(兼容旧) + minEngineVersion(逼升级)** 两套机制配合：只要旧引擎还能进游戏（外服 41 仍可登录），就必须用守卫兼容

## 注意事项

- **改 C# 后不 Clear+Make 生成绑定，Lua 完全调不到新方法**——这是最容易漏的一步，提交前必做
- `Lua_HudGui_*.cs` 是自动生成的，**勿手改**
- 守卫阈值 = 新 C# 接口进入的引擎版本号（config.lua ENGINE），**不是**外服旧包版本号
- 审代码注意**孤立字符**：编辑时手滑输入的裸 `3`/标点会导致整文件加载失败，且不在逻辑行附近不易察觉
- timer 回调里用外层 local 当时间，要分清**快照(创建时刻)**还是**动态(每次取)**——倒计时类必须动态 `SERVER_TIME.getCurrServerTime()`

- **reverse 公式几何原理**（理解 rectX 怎么来的）：HUD 的 rect `(x,y)` 是矩形**中心点**（非左上角——shader 单位 quad `[-0.5,0.5] × rect.zw + rect.xy` 决定）。遮罩宽 = `w*progress`，扫光方向 = 把某条边钉死不动：正向(左边缘钉图标左) `rectX = x - w*(1-p)/2` → 从右往左扫；反向(右边缘钉图标右) `rectX = x + w*(1-p)/2` → 从左往右扫。`(1-p)`="已消失比例"，`w*(1-p)/2`=中心偏移量，钉左减、钉右加。UV 同步：反向时 `uvX = uvRect.x + uvRect.z*(1-p)`（从右侧取，跳过消失段）。

## 关联文件

| 角色 | 路径 |
|------|------|
| 改的 C# | Assets/csharp/external/HudGui/HProgressBar.cs |
| SLua 绑定(自动生成) | Assets/slua/LuaObject/Custom/Lua_HudGui_HProgressBar.cs |
| 版本号定义 | Assets/StreamingAssets/script/base/module/config.lua (ENGINE=43/SCRIPT=274) |
| 安装钉死版本 | Assets/StreamingAssets/script/base/module/client_repair/overlap_install.lua |
| 强制更新判断 | Assets/StreamingAssets/script/base/panel/login/Login.lua:527 |
| Lua 调用点(本次) | Assets/StreamingAssets/script/s8/module/sceneUI/entityInfoIcon.lua |
| Lua 工厂 | Assets/StreamingAssets/script/base/module/uifunclib.lua:2103 createHudProgressBar |
| timer API | Assets/StreamingAssets/script/base/module/timerHandler.lua:18-33 |
