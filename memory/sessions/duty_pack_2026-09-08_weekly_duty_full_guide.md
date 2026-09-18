---
project: duty_pack
date: 2026-09-08
seasons: 仓库级工具链（无赛季概念）
description: 首次值日前完整梳理打包工具链+生成值日清单，含本周(09_09/279)版本数字、SVN安全边界确立、PM清单模式、海外节奏影响分析
related_projects:
  - project_duty_pack
---

# 值日打包 (仓库级) - 2026-09-08 周值日全景梳理与清单生成

## 本次任务
用户首次值日（2026-09-08 周二 ~ 09-14 下周一）前，完整梳理 `D:\y11\client\branch\` 工具链、验证版本号、生成可照抄的值日清单（落盘桌面），并确立 AI 使用 SVN 的安全边界。

## 本周版本数字（值日锚点，每周变化）
| 对象 | 分支 | patch 版本 |
|---|---|---|
| 彩蛋服(周三)/正式服(周四) | 2026_09_02 | 277 → 278 |
| 周版本服 | 2026_09_02 → 周二21:30后 2026_09_09 | 278 → 279 |

已验证来源：远程 `svn://81.71.45.37/y11_client/branch/auto_create_branch_record.txt`（当时值 = last 2026_08_26 / new 2026_09_02 / ver 278）。**本地 D 盘同名文件过时（停在 275），读版本号一律以远程或打包机为准。**

## 本周事件与决策
### 周二晚"打02资源"时间窗问题
- 场景：21:21 有人请打 09_02 资源，21:30 出分支、23:55 Week 工程自动 `svn sw` 切 09_09
- 结论：此刻手动触发 `y11_week_artist_pipeline` 打的确实是 02 资源（Week 尚未切），正确；但必须 23:00 前跑完
- 跨 23:55 的风险链：打包脚本在 assetBundleOutput 目录直接 `svn ci` → 提交目标是**目录当前指向的分支** → 中途被切则 **02 资源污染进 09_09 分支**；另有 Unity 读文件被切走、svn 锁导致切换失败
- 预案：预估跨点 → 找导师临时禁用 `y11_auto_switch_artist_and_source` 定时构建，跑完手动补跑切换；不急则等明早（周三标准流程 `y11_formal_artist_pipeline` 本来就打 02 资源，Formal 工程 23:55 恰切到 09_02）
- 兜底：明早 `svn info` Week 工程(应 09_09)/Formal 工程(应 09_02) + `svn st`；切换失败补救 = `svn cleanup` + Jenkins 重跑切换 job（导师文档写明）

### PM 消息模式（重要：后台配置的操作范围来源）
彩蛋/周版本升版本当天 PM 会发服务器清单（上周实例）：
- 彩蛋：国服升彩蛋1-4、台服升彩蛋1（0826版本）
- 周版本：国服周版本服1-6+评测服+运营测试服、台服周版本1（0902版本）
**后台按当天 PM 清单配置，清单不来主动催。** PM 的"日期版本"（如 0902）= 分支名后缀 = 可换算 patch 版本号。

### 海外节奏（2026-09 时点，时效性信息）
- 台服：已正式运营，跟国服同节奏，后台多配一组列表；CDN 走 target=1（uploadTw 已废弃注释）
- 东南亚：9/17 公测用 0902(=278) → 本周打的 278 即公测底版，质量要求高；9/24 首次维护升 0916(280)
- 韩国：9/22 删档测试用 0909(=279) → 09_09 分支寿命超一周，下周出 09_16 后不废弃；将来补 patch 用 `makePatch.py 2026_09_09 279 2`
- Sea/Kr 的 serverInfoCode 8 月上旬后无提交，公测/删档配置有专人，值日无操作项

### 历史节奏数据（patchSvnRev svn log 还原上周，作本周参照）
- 周一 2 次、周三 ~15 次（含 18:10/21:14 两次全量重打，最晚凌晨 01:49）、周四 9 次、周五 1 次、**周末 0 次**、下周一 4 次
- 结论：一天多次增量是常态；"new patch"=全量提交消息、"modify patch"=增量；值日到下周一为止

### 执行偏差（已核实）
导师文档要求彩蛋配置后提交 `serverInfoCodeTest.lua` 至 SVN，但 `serverInfoCode` 目录最后提交停在 2026-08-06（作者=导师本人），近一个月值日生只配后台网页未回写 SVN。口径待导师确认，此前按"只配后台"执行。

### 待导师确认事项（用户值日时口头问，非代码 TODO）
1. serverInfoCodeTest.lua 提交 SVN 这步是否仍执行
2. 新分支 config.lua 的 SCRIPT 递增在哪台机器改、是否有人代做
3. 每次增量上传后后台热更列表是否每次同步

## 流程变更记录（09-08 晚，同事提交，周三下午全量段自动化）
- makePatch.py：`isFullPatch` → 自动 `uploadPatch.doUpload(versionCode, 1)` 传所有 CDN；uploadPatch.py 抽出 doUpload()（命令行兼容）
- 新 Jenkins job `y11_week_make_patch`：权限校验仅放行定时器/rastar-jenkins 用户 → 跑 makePatch.py 1；week pipeline 周三首构构建完自动触发它
- week pipeline 重写：三态参数（Harmony 默认 auto=仅周三首构）、平台串行、定时仅周一二四五 10/16 点（周三无定时）、周三首构=维护模式(switch+全构建+触发 make_patch)
- formal/week2 pipeline 改异步触发 + 新增 BUILD_HARMONY 参数（默认 false，彩蛋是否需要鸿蒙待确认）
- **已识别风险**：①上游触发的 make_patch cause=UpstreamCause 过不了权限校验，疑似被 ABORT（首跑重点盯，ABORT 则手动跑 makePatch.py 1 等效）②自动链无 up Week，点 pipeline 前必须先编译 ③任何全量即自动上传——禁对已外放版本(277/278)打全量 ④周三首构失败重跑须勾 FORCE_MAINTAIN ⑤rawBuild 需 Script Approval
- 桌面值日清单周三段已同步更新为新流程

## 关联文件
| 角色 | 路径 |
|---|---|
| 值日清单产物 | d:\xiang.liu1\Desktop\值日清单_2026-09-08.md（本周专用） |
| 用户笔记 | d:\xiang.liu1\Desktop\patch流程图.md（用户本人维护） |
| 导师权威文档 | d:\xiang.liu1\Desktop\y11\y11patch流程.md（含后台矩阵/打包机连接信息/密码，**外发需脱敏**） |
| SVN 操作红线 | 见 project_duty_pack.md "SVN 安全使用边界" |
