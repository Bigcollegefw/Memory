---
project: duty_pack
date: 2026-11-17
seasons: 仓库级工具链（无赛季概念）
description: Y11ServerConfigTool 逆向分析全貌 + 11/17周值日清单(287/288) + SOCKS 1080 portproxy 打通 + 工具优先工作流确立
related_projects:
  - project_duty_pack
---

# 值日打包 (仓库级) - Y11ServerConfigTool 工具分析与代理环境打通

## 本次任务
值日周（2026-11-17 周二 ~ 11-23 下周一）准备与执行：生成新周清单、逆向分析新工具 Y11ServerConfigTool.exe、打通 syncOnlinePatch 的 SOCKS 代理环境。**确立工作流：值日打 patch / 热更优先用 Y11ServerConfigTool**。

## 本周版本数字（实测校准过）
| 对象 | 分支 | 版本 |
|---|---|---|
| 彩蛋/正式 | 2026_11_11 | 286→287（周三升） |
| 周版本 | 2026_11_18 | 288（11/17 21:30 出分支） |

- 实测 record（11/17）：last 2026_11_04 / new 2026_11_11 / ver 287
- **⚠️ 国庆周 2026_10_07 未出分支**：按"09_30=282 每周+1"推算会多算 1。教训：**版本号推算必须以 record 实测校准，假期可能断档**
- 产物：`d:\xiang.liu1\Desktop\值日清单_2026-11-17.md`（含工具双路线；旧 09-08 清单保留）

## Y11ServerConfigTool 分析结论（exe 逆向，仓库无源码）
- 位置：`D:\y11\client\branch\tools\Y11ServerConfigTool.exe`，PyInstaller + Python 3.11 + tkinter，**仓库里没有 .py 源码**
- 逆向方法：CArchive TOC 解析 → PYZ 模块抽取 → pyc 字符串常量扫描（脚本留在 `%TEMP%\pyi_toc\`，可能已被清理）
- **四页签**：
  1. **服务器配置**：12 后台下拉(backends.json) → 自动登录 → 拉 game_config_debug/rastar.lua、serverInfoCode 等编辑；服务器列表有可视化表格(patchVersion/开服/推荐位)；Ctrl+S diff 预览
  2. **Patch 热更新**：onlinePatch.lua 白名单编辑（正式 `patch`/彩蛋 `patch_test` 组），**提交末尾序号自动+1**（如 287_1→287_2），「同步 Patch 到 SVN」按钮调 syncOnlinePatch.py
  3. **编译 Patch**：doOnlinePatch.bat 的 GUI（版本+SVN rev+CDN 选择 1全/2大陆/3海外，实时日志）
  4. **远程主机**：内置 SSH 终端(paramiko) + 四快捷按钮（打 Week 增量/上传 Week Patch/打 Formal 增量/上传 Formal 增量）；实际命令 `cd /Users/y11/Project/tools/branch/tools/patch/ && python3 makePatch.py 2` 等，**自动读 record 填日期版本**
- API：`/api/login`、`/api/getServerList`、`/api/saveGroupData`、`/api/getPatch`、`/api/savePatch`（带 token；syncOnlinePatch 用的免登录 `/client/getPatch` 是客户端同源接口）
- 安全机制：luac(Lua 5.1) 语法错禁传 / 远端指纹冲突拦截 / 草稿(.draft.json)绑后台+分组+版本+文件名 / 上传前备份(`%LOCALAPPDATA%\Y11ServerConfigTool\backups\`) / 上传后回读核对 / **失败不自动重传**（防重复提交）
- **边界**：无全量按钮（周三全量照旧 Jenkins/手动 makePatch.py 1）；不碰 BuildSystem（up Week 永远手动）；exe 依赖旁边 `online_patch\syncOnlinePatch.py`，别挪出 tools 目录；`--demo` 演示模式练手（不连后台不上传）

## 本机 SOCKS 代理环境（2026-11-20 一次性配好，持久）
- 背景：`syncOnlinePatch.py` / `syncServerInfoCode.py` 写死 `socks5h://127.0.0.1:1080`（trust_env 注释=不读系统代理）
- 用户梯子：Mihomo Party（内核 v1.18.10），只听 **7890(mixed，支持 SOCKS5)/7891/7892**；「覆写 mixed-port: 1080」实测不生效（该版本 GUI 自管端口）→ 放弃 GUI 路线
- **最终方案：Windows 端口转发**（管理员执行一次，持久，重启电脑仍在）：
  - 加：`netsh interface portproxy add v4tov4 listenport=1080 connectaddress=127.0.0.1 connectport=7890`
  - 回退：`netsh interface portproxy delete v4tov4 listenport=1080`
  - 查看：`netsh interface portproxy show all`
- 验证：SOCKS5 握手 + CONNECT 测试，**5 地区后台（大陆3737/台uj/sea/kr/jp rastargames）全通**
- **前置条件：跑同步前 Mihomo Party 要开着**（它关了 1080→7890 落空，效果回到 10061 拒接，不会更糟）
- 模式影响的是"怎么出去"不是"通不通"：规则=大陆直连海外走节点（理论最优）；全局=全出海（实测可通）；**直连=用户习惯模式，实测脚本可用**（海外后台从国内可直连）
- 坑：加 portproxy 后 `netstat :1080` **永远显示 LISTENING**（转发服务在听），判 Mihomo 在岗要查 `:7890`

## 值日相关机制知识点（已核实代码）
- **seasonFileInfo**：定义=`tools/patch/seasonFile.json`（按赛季 dirList：`world_N` 三件套 backgrounds/worldmaps/scene-map + 共享 gui_template/{citybosscamp,act1034,classics}+ui/classics；fileList 全空）；生成=makePatch.py `genSeasonFileInfo` 遍历 fileInfo 按路径归类 → `patch_dir/{ver}/seasonFileInfo_{plat}.lua`；md5 没变沿用旧 v（懒全量）→ 赛季资源不动它就不变；客户端 patch.lua 把赛季文件排除出通用热更，`getSeasonDownPatchFileList(season)` 按当前赛季下载
- **INSTALL_VERSION.SCRIPT**（config.lua）：包自报的热更版本号；resSubPatch.lua 用它拼 `{CDN}/{SCRIPT}/{plat}/resPackInfo.lua` 下载地址（对不上→拉错/404）；overlap_install.lua 对比上次安装值，变了=覆盖安装→清空热更缓存全量重更。**递增机制三分工**：record ver 自动+1（周二21:30 job）；新分支 config.lua SCRIPT 人工递增（11_18: 287→288）；主干周四 merge 带回。SCRIPT 与 CDN 版本目录错位不报错但拉错资源，最难察觉
- **syncOnlinePatch.py**：5 地区 × patch/patch_test 拉 `/client/getPatch` → 存 `onlinePatchRecord/{ver}/{地区}/tmpOnlinePatch{,_test}.lua` → TortoiseProc 弹窗**人工提交**；空内容不落盘（后台没配该版本=正常跳过）；下载后 LF→CRLF；SVN 存档目的=后台配置无历史，按版本快照留痕

## 工作流偏好（用户明确）
- **值日打 patch / 热更优先用 Y11ServerConfigTool**（手动 Termius 为兜底）
- Mihomo 习惯用直连模式，实测同步脚本可用

## 关联文件
| 角色 | 路径 |
|------|------|
| 值日清单产物 | d:\xiang.liu1\Desktop\值日清单_2026-11-17.md |
| 工具 exe | D:\y11\client\branch\tools\Y11ServerConfigTool.exe |
| 同步脚本 | D:\y11\client\branch\tools\online_patch\syncOnlinePatch.py（bat 同名） |
| 姊妹脚本 | D:\y11\client\branch\tools\patch\syncServerInfoCode.py（同走 1080，已一并修好） |
| seasonFile 定义 | D:\y11\client\branch\tools\patch\seasonFile.json |
| 客户端热更 | Assets/StreamingAssets/script/base/module/client_os/patch.lua |
| 导师权威文档 | d:\xiang.liu1\Desktop\y11\y11patch流程.md（含密码，外发需脱敏） |
