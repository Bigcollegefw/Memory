---
project: login_patch
date: 2026-11-17
seasons: "s1~s10 + s1001 通用 (全部在 base/ 层)"
description: 玩家反馈卡"检验资源合法性"排查：四层原因链实锤(杀软锁_temp→坏zip缓存命中→解压静默失败→md5 nil时format崩溃掐断自愈链)，零改动纯排查
related_projects:
  - project_duty_pack
  - project_fgui_package
---

# 登录热更补丁 (全赛季) - 卡"检验资源合法性"全案：holySteleData 坏 zip

## 本次任务
值日处理玩家反馈：登录点 btnEnter 后进度条页永远卡在"检验资源合法性"。通过 login.log + error.log 双日志定位到四层叠加原因，给出玩家侧自救方案（删 Data 文件夹）。纯排查，零代码改动。

## 改动文件
| 操作 | 文件路径 | 说明 |
|------|----------|------|
| (无) | — | 纯排查会话，未改任何代码 |

## 问题现场与判定要点
- 现象：PC 包（userjoy 台湾渠道 beta 环境也适用，本案 debug 服），服务器版本 287 周版本，每次点开始游戏必卡，重装/清缓存无效反馈
- **login.log 特征**：每次时间线止于 `patch onUnzipFileFinish`，之后既没有 `patch patchFinish version:287 hasDown:true`（成功出口）也没有 `checkMd5 failed`（失败出口）→ 流程死在校验循环内部
- **error.log 特征**（login.log 不记 Lua 错误，必须看 Unity 侧 error log）：`patch.lua:167: bad argument #3 to 'format' (string expected, got nil)`，出现时刻与 login.log 的 onUnzipFileFinish 一一对应；另有下载期一串 `IOException: Sharing violation on path ...*.zip_temp`

## 四层原因链（实锤，非猜测）
1. **下载层**：C# 下载器先写 `.zip_temp` 再改名 `.zip`；杀软实时扫描/上次失败句柄未释放+0.1s 快速重试（patch.lua:427-431）→ sharing violation → 留下损坏 zip 但回调最终报 SUCCESS（onDownFinish 能走到说明全量报成功）
2. **缓存层**：`isFileDowned` (patch.lua:78-91) 只查"downRecTbl 记录 md5 匹配 + zip 文件存在"，**不校验 zip 完整性** → 坏 zip 永久缓存命中，后续重试 login.log 显示 `doPatch end ... downedCnt:1686/1829`（而非 0），直接跳过下载进解压
3. **解压层**：`decompressToDirectory` (patch.lua:245) 返回值无人检查 → 坏 zip 解不出文件静默跳过 → unzipPatchData 里缺 `.bytes` 文件
4. **校验层**：`getMD5HashFromFile` 对缺失文件返回 nil → 进失败分支 → **patch.lua:167 `string.format` 拿到 nil 直接抛 Lua 错** → luaTimer 的 xpcall 掐断回调 → 37553"下载资源失败"弹窗没弹、checkFailList 清 downRecTbl 的自愈逻辑没跑 → UI 永卡状态 6
- 设计本意是自愈的：校验失败→37553 弹窗→BASE_REBOOT 重启→只重下坏文件（patch.lua:210-221 清 checkFailList 文件的下载记录）。被 nil format 一崩整条链瘫掉
- **为什么恰好是 holySteleData 这批**：几百个几 KB 小文件=几百个小 zip，20 并发连续创建 `_temp` 最易触发杀软；大文件反而不容易撞

## holySteleData 是什么
- `script/autocode/state/s6/holySteleData_1001/holySteleData_1001_{x}_{y}.bytes`：s6 赛季世界地图按格子坐标拆分的圣碑/大营建造地块阻挡数据，autocode 生成，消费方 `s6/module/campBuildBlockLib.lua:70`（s6~s10 均有 campBuildBlockLib）

## 解决方案（分层）
- **玩家侧（话术）**：关游戏 → 删 `三國群英傳：策定九州_Data\Data` 整个文件夹 → 重开等重下（~250MB）。这等于手动按了登录界面 btnClean（Login.lua:788 `removeDir(gameDataDir)`+reboot，官方文案 37335"将重启游戏并重新下载更新内容"）——官方本就设计了此操作是安全的，不丢账号（账号在 SDK/渠道侧）
- **防复发**：游戏目录加杀软白名单（sharing violation 根源）
- **验证清理生效**：重跑后 login.log 应出现 `doPatch end ... downedCnt:0`；downedCnt 非 0 = 缓存没清掉（本案"btnClean 没用"的真相就是没清成）
- **是否重打 patch 的判定**：仅当多台机器卡**同一个文件**且从 CDN 手动下载该 zip 也损坏才考虑；单机 sharing violation 指向本地，CDN 数据无罪
- 代码修复建议（**未实施，属项目决策**）：patch.lua:167 的 packMd5 套 `tostring()` 一行兜底，修好后任何机器 zip 损坏都会走弹窗自愈而非死卡；base 层文件需全赛季同步

## 可复用模式：热更补丁机制（排查前先懂这个）
- **粒度**：一个变更文件 = 一个 zip。CDN 命名：`constructFileNameWithMd5`（funclib.lua:694，md5 插文件名前）+ `genDownUrl`（patch.lua:275，`assets/` 前缀→`platform_res/{pc|android|ios|harmony}/assets/`，去扩展名补 .zip）→ `{cdn}/patch/{version}/{路径}/{md5}_{文件名}.zip`
- **例外**：seasonFileInfo 无服务器 md5 时明文 .lua 下载（patch.lua:766-772 else 分支）；fileInfo 永远 zip
- **客户端落盘链**：zip → `downPatchPath/原路径.zip`（断点记录 downPatchRec.dat，30 个一批追加）→ 解压 `unzipPatchData/` → md5 校验 → 复制 `patchData/`（加载时 patchData 优先于安装包 StreamingAssets 生效）
- **PATCH_UPDATE 面板**（base/panel/PatchUpdate.lua，Loading 包）：`PanelState` 控制器 8 态 [下载服务器列表,下载热更列表,下载热更文件,下载fileInfo,下载补丁文件,解压文件进度,**检验资源合法性**,复制文件进度]，全靠 HOOK 驱动 setControllerIndex；状态 6 文案=语言表 11173、状态 7=11174；组件树见 .claude/fgui_hierarchy/Loading.md:101
- **注意区分**：LOGIN_LOAD（base/panel/loading/loginLoad.lua，登录 loading 进度条 8 阶段 textId 39025~39031"正在检查游戏更新..."）是**另一个面板**，别和 PATCH_UPDATE 混淆

## 排查方法论（下次直接套）
1. "卡在某文案" → 语言表反查 ID（11173）→ FGUI 层级文档找控制器状态（Loading.md PanelState[6]）→ 反查 hook（VerifyPatchFile）→ 调用点（onUnzipFileFinish）
2. login.log 时间线关键字速查：`doPatch end sumSize/downedCnt`(下了多少) → `startUnzipPatchFile` → `onUnzipFileFinish`(进校验) → `patchFinish version`(成功) / `checkMd5 failed`(失败明细带文件名+双侧md5)；**缺哪个出口日志就死在哪**
3. Lua 错误不在 login.log，在 Unity error log（PC: `%USERPROFILE%\AppData\LocalLow/<公司>/<产品>/Player.log` 或游戏目录 error.log）
4. 死卡判别法（给不出日志的玩家）：PATCH_UPDATE 进度条的"..."点动画还在动=Lua 流程断（引擎活着），冻住=主线程堵原生调用
5. DEBUG_PRINT.writeLog 落盘位置：`getGameDataPath()/对应文件名`（print_log.lua:22）

## 关联文件
| 角色 | 路径 |
|------|------|
| 登录入口/清理按钮 | base/panel/login/Login.lua (tryLogin:629, checkDoPatch:407, btnClean:788) |
| 热更核心 | base/module/client_os/patch.lua (isFileDowned:78, 解压:245, 校验:154-222) |
| 热更进度面板 | base/panel/PatchUpdate.lua |
| 登录 loading 面板 | base/panel/loading/loginLoad.lua |
| 打包上传侧(互补) | 见 project_duty_pack.md |

## 已知问题（已核实事实）
- patch.lua:167 的 string.format 在 getMD5HashFromFile 返回 nil（解压产物缺失）时抛 `bad argument #3 (string expected, got nil)`，导致校验失败分支的弹窗/清缓存/日志全部不执行，UI 永久停留"检验资源合法性"（2026-11-16/17 PC 包 287 版实锤）。是否加 tostring 兜底属项目决策，未实施
- isFileDowned 不校验 zip 内容完整性，损坏 zip 一旦写入 downRecTbl 记录即永久缓存命中，btnClean/删 Data 是唯一可靠清除手段
- decompressToDirectory (patch.lua:245) 返回值未检查，解压失败无任何日志
