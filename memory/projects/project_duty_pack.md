---
project: duty_pack
description: 值日打包工具链全景：周版本热更体系/版本号机制/每日流程命令/后台矩阵/SVN安全边界/值日管家工作流
---

# 值日打包工具链 (duty_pack)

> 值日 = 周版本热更打包轮值，周期**周二 ~ 下周一**（周末除外）。工具仓库在 `D:\y11\client\branch\`，实际打包跑在 **mac mini 打包机**（Termius ssh 连，python 命令为 `python3`，连接信息见导师文档）。

## 值日管家工作流（AI 生成新一周值日清单的步骤）

用户说"调出记忆生成当周值日清单，流程不是死的会更新"，每次生成时按此流程：

1. **取当前版本号**：`svn cat svn://81.71.45.37/y11_client/branch/auto_create_branch_record.txt`（只读，安全边界内）→ 得 last_date / new_date / week_script_ver
2. **推算本周数字**：若已过周二 21:30，record 已翻新 → 彩蛋/正式服 = last_date 分支 @ ver-1、周版本 = new_date 分支 @ ver；若未翻新则先按旧值算周二白天、再给翻转后的值
3. **核对流程变更**：问用户"导师文档/流程这周有没有更新？"——重点看 y11patch流程.md 的修改时间与内容差异；PM 清单当天才有，清单是后台配置的操作范围
4. **按模板生成清单**（见下文"值日节奏"），套入本周具体数字，落盘桌面
5. **周特殊事件检查**：问一句本周是否有海外上线/送审/特殊维护（影响是否要打特定分支资源、后台多配地区）

## 版本号体系（核心机制）

- `auto_create_branch_record.txt`（branch/ 根目录，SVN 远程为准）：`last_date`(上周分支=待外放=彩蛋/正式服) / `new_date`(本周分支=周版本服) / `week_script_ver`(周版本号)
- 周二 21:30 出分支后自动翻新：last←new、new←明天日期、ver+1
- **⚠️ 假期断档**：2026 国庆周(10_07)未出分支，按"每周+1"推算会多算 1——推算值必须以 record 实测校准
- **懒全量**：版本 N 的"全量"= N-1 的 patch_dir 为底合并增量（fileInfo 每文件带版本号 v，未变文件客户端不重下）→ 必须出完分支立即打全量，后续靠增量刷
- 分支 config.lua（`script/base/module/config.lua`）的 `INSTALL_VERSION.SCRIPT` 跟随 ver（已验证 09_02 分支=278）；`ENGINE` 仅出新包递增；分支改动周四 merge 回主干
- `patchSvnRev/{分支}.txt` 记录该分支上次增量基准 rev（makePatch 自动维护，勿手改；增量失败且已提交时需回退此文件——找导师）

## 两套热更体系

| | tools/patch/（周版本） | tools/online_patch/（线上紧急） |
|---|---|---|
| 场景 | 每周例行值日 | 线上事故救火 |
| 驱动 | 版本号（record） | svn rev 白名单 |
| 清单 | fileInfo_{plat}.lua 全量表 | tmpOnlinePatch.lua 白名单（贴到 http 服务器 onlinePatch.lua） |
| 入口 | makePatch.py + uploadPatch.py | doOnlinePatch.bat 一条龙 |

## 命令速查（Termius，工作目录 /Users/y11/Project/tools/branch/tools/patch）

```bash
# 日常增量（除周三外每天，16:00 pipeline 跑完后；前置 BuildSystem: up Week）
python3 makePatch.py 2                  # 增量，自动读 record（不自动上传）
python3 makePatch.py 1                  # 全量（=最新分支@ver，基于ver-1）⚠️2026-09-08起 isFullPatch 即自动 doUpload(版本,1) 传所有CDN
python3 makePatch.py {分支} {版本} 2     # 指定分支增量（彩蛋/往周补丁，不自动上传）
python3 makePatch.py {分支} {版本} 1     # 指定分支全量 ⚠️同样自动上传——禁止对已外放版本跑全量(md5会变)
python3 uploadPatch.py {版本} 1          # 手动上传；2=大陆 3=东南亚(台/东南亚/越南)
python3 genFileInfoMd5.py {版本}         # 补打某版本 md5 清单（自动上传后事后取md5用）
```

BuildSystem（浏览器 192.168.5.137:8092）：`bInfo Week` 查目录指向 / `bSwitch Week {分支}`（仅维护模式）/ `full|up Week{,2}|Formal` / `enterMaintain|exitMaintain`（不回显、只认当前IP、**必须退**）

Jenkins（浏览器 192.168.32.79:8080）：
- 自动：`y11_auto_create_branch`(周二21:30) / `y11_auto_switch_artist_and_source`(周二23:55) / `y11_auto_switch_script_compile` / `y11_week_artist_pipeline`(工作日10:00/16:00定时)
- 手动：`y11_formal_artist_pipeline`(周三早打上周分支资源1~1.5h) / `y11_week_artist_pipeline` 周三手动点(强制全平台构建)；平台 job 别同时跑

## Y11ServerConfigTool 桌面工具（2026-11 起，值日优先用它）

exe 在 `tools/Y11ServerConfigTool.exe`（PyInstaller 打包，仓库无 .py 源码，逆向分析结论见 11-17 session）。四页签：
1. **服务器配置**：12 后台下拉 → 自动登录 → game_config_debug/rastar.lua、serverInfoCode 在线编辑（服务器列表可视化表格改 patchVersion/开服/推荐位；Ctrl+S diff 预览）
2. **Patch 热更新**：onlinePatch.lua 白名单编辑（正式/彩蛋组），提交序号自动+1，「同步 Patch 到 SVN」调 syncOnlinePatch.py
3. **编译 Patch**：doOnlinePatch.bat 的 GUI（版本+SVN rev+CDN 1全/2大陆/3海外，实时日志）
4. **远程主机**：内置打包机 SSH 终端 + 四快捷按钮（打/传 Week·Formal 增量），自动 cd patch 目录、**自动读 record 填日期版本**（发送前仍要肉眼核对）

- 安全机制：luac 语法错禁传 / 远端指纹冲突拦截 / 草稿绑后台防串 / 上传后回读核对 / **失败不自动重传**（先重新拉取核对再决定）；备份在 `%LOCALAPPDATA%\Y11ServerConfigTool\backups\`
- 边界：**无全量按钮**（周三全量照旧 Jenkins/手动 makePatch.py 1）；**不碰 BuildSystem**（up Week 手动前置不变）；exe 依赖旁边 online_patch 目录别挪走；`--demo` 演示模式练手
- 用户工作流：**值日打 patch/热更优先用工具**，Termius 手动为兜底

## 本机代理环境（2026-11-20 一次性配好，持久）

`syncOnlinePatch.py` / `syncServerInfoCode.py` 写死 `socks5h://127.0.0.1:1080`（trust_env 注释，不读系统代理）；本机 Mihomo Party 只听 7890(mixed，支持 SOCKS5)/7891/7892，「覆写 mixed-port:1080」不生效（GUI 自管端口）。**已加 Windows 持久端口转发 1080→7890**：
- 加/删/查：`netsh interface portproxy add v4tov4 listenport=1080 connectaddress=127.0.0.1 connectport=7890` / `... delete v4tov4 listenport=1080` / `... show all`（管理员）
- 前置：跑同步前 **Mihomo Party 要开着**（用户习惯直连模式，实测海外后台可直连、脚本可用；规则/全局模式也可用）
- 判活：查 `netstat -ano | findstr :7890`——加转发后 `:1080` 永远 LISTENING，不能作为判据

## 值日节奏（每周模板）

- **周二**：16:00 后日常增量（注意 21:30 前 record 未翻，版本号还是上周的！）；21:30 验收出分支(`svn ls .../script_branches | tail -3`)；新分支 config.lua SCRIPT 改新 ver；23:55 自动切 Week
- **周三**（⚠️2026-09-08 流程变更，下午全量段自动化）：早验收(record/svn info Week + Formal/bInfo——**record 没翻则自动全量会打错版本，必查**) → 手动 formal pipeline（注意新参数 BUILD_HARMONY 默认 false，确认是否勾）→ 彩蛋升版(~11:00: `up Week2` → `makePatch.py {last分支} {ver-1} 2` → 手动 upload → 后台按 PM 清单配：**清空热更列表**/填 md5/注释旧版) → 下午：**先 BuildSystem `up Week`（硬前置，自动链不编译）** → 手动点 y11_week_artist_pipeline（周三首次=维护模式：自动 switch+四平台串行含鸿蒙）→ 构建完自动触发 `y11_week_make_patch`（makePatch.py 1 → **自动传所有CDN**）→ 盯 make_patch 是否被其权限校验 ABORT（上游 UpstreamCause 过不了"仅定时器/rastar-jenkins"校验，疑似 bug；ABORT 则 fallback 手动跑 makePatch.py 1，同样自动上传，并报同事修）→ `genFileInfoMd5.py {ver}` 补 md5 → 后台 → 晚 20:30~22:00 彩蛋增量+周版本增量（增量不受自动化影响）
- **周四**：正式服维护(enterMaintain → bSwitch Formal {last分支} → full Formal → **exitMaintain**) → 后台 game_config_rastar.lua 清旧热更列表/同步 md5/彩蛋热更列表同步正式 → 09_09 改动 merge 回主干 → 16:00 后日常增量

**流水线自动化注意（2026-09-08 起）**：week pipeline 参数 BUILD_HARMONY=auto（仅周三首构构建，**非周三手动触发默认跳鸿蒙**，要全平台手动选 build）；周三首构失败直接重跑=非首次（不 switch/跳鸿蒙/不触发 make_patch），**重跑须勾 FORCE_MAINTAIN**（它会联动全量+自动上传，慎用）；pipeline 用 rawBuild 需 Script Approval，报"Script not approved"找同事批；定时器仅周一二四五 10/16 点，周三无定时（首构必为手动）
- **周五/下周一**：日常增量 ×N（一天多次是常态，上周参照：周一4次/周五1次）
- **周末**：不打（上周零记录）；群要求 hotfix 才跑
- 明早验收/兜底：`svn info` 四平台工程 + `svn st`；切换失败 = `svn cleanup` + Jenkins 重跑切换 job

## 后台矩阵（导航，账号密码见导师文档勿复述）

- 大陆正式 `https://y11-ht.rastargame.com:4432/`（game_config_rastar.lua 正式 / game_config_debug.lua 彩蛋）
- 内服 `https://cdjz-ht.rastargame.com:4432/`（game_config_test.lua）、评测 :4442、送审 :4452（game_config_version.lua / channel.lua）
- 台服/东南亚/韩国/日本各有正式+送审+报错后台（URL 见导师文档末尾链接表）；地区配置代码在 `tools/patch/serverInfoCode/{MainLand,Tw,Sea,Kr}/`
- md5 结构：MainLand/Tw/Sea 用 cn(大陆)+zh(港台) 双套，Kr 用 kr={四平台}；CDN：大陆 .cos.yaml / 海外 .cosSea.yaml（腾讯云COS，coscli）
- 彩蛋目录 20251015 后与正式合并，uploadPatch 一次全生效

## SVN 安全使用边界（与用户约定的红线，长期有效）

1. **只读五类**：`svn ls / cat / log / info / diff` 之外一律不执行（尤其 ci/mkdir/del/lock/远程 sw）——写操作永远用户亲手做
2. **不用脚本内置打包账号**(y11pack)，只用本机缓存的用户个人凭证
3. **不批量导出**：不 export 整目录、不循环 dump、不遍历目录树；按需查具体文件/rev；单会话远程查询 < 几十次
4. **优先读本地 working copy**；本地过时提醒用户手动 `svn up`，更新动作由用户执行
5. **不伪装**：拒绝任何"抹平行为特征/反检测/模拟人类节奏"类脚本——正当操作不需要伪装，需要伪装的操作本身不该做
6. 依据：svn:// 协议（svnserve）无读操作 hook、默认无细粒度访问日志；只读+人类节奏=正常查资料，无需担心；真正风险在读出的敏感内容外流——**密钥/账号/密码/md5 不复述不落盘，只指路文件**（另见系统记忆 security-secrets-never-reproduce）

## 本地副本过时提醒（值日时）

D 盘 checkout 停在 2026-08-18：`tools/patch/serverInfoCode/`(停在274)、`patch_dir/`(275)、`patchSvnRev/`、`auto_create_branch_record.txt`(275)——看最新值前先 `svn up` 或直接查打包机/远程

## 相关会话
- [duty_pack_2026-09-08_weekly_duty_full_guide.md](../sessions/duty_pack_2026-09-08_weekly_duty_full_guide.md) — 首次值日全景：本周数字278/279、打02资源时间窗、PM清单模式、海外节奏、执行偏差与待确认事项
- [duty_pack_2026-11-17_y11serverconfigtool_proxy.md](../sessions/duty_pack_2026-11-17_y11serverconfigtool_proxy.md) — Y11ServerConfigTool 逆向全貌/四页签用法与边界、SOCKS 1080 portproxy 打通、国庆断档版本号校准教训、seasonFileInfo 与 INSTALL_VERSION.SCRIPT 机制
- [login_patch_2026-11-17_verify_stuck_holystele.md](../sessions/login_patch_2026-11-17_verify_stuck_holystele.md) — 值日玩家问题处理：客户端卡"检验资源合法性"四层原因链与自救话术（客户端侧机制详见 [project_login_patch.md](project_login_patch.md)）
