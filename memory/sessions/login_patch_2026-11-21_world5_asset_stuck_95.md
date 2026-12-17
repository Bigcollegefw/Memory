---
project: login_patch
date: 2026-11-21
seasons: s1~s10 + s1001 通用（案例资产在 s5/world_5，正式服 1111 分支）
description: 正式服 Z3(S5) 全量卡"正在載入遊戲資源..."95%：world_5 地图资产数据损坏 → WorldDataManager NRE 被吞 → 主界面链断；SVN 单文件回退 + 重打热更解决
related_projects:
  - project_login_patch
  - project_duty_pack
---

# 登录加载卡 95% world_5 资产损坏全案 (正式服 1111 分支)

## 本次任务
正式服（1111 分支，包名 com.userjoy.str 台服）玩家卡「正在載入遊戲資源...」95%，真机+模拟器都复现、重启必卡、但"有概率能进"——定位为 287 热更带入了损坏的 s5 世界地图资产，导师 SVN 回退资产后重打热更解决。

## 症状的三个关键特征（定位的起点）
1. 文案「正在載入遊戲資源...」= textId 39031，是 **LOAD_SCENE(0.65~0.95) 与 LOAD_MAIN_UI(0.95~0.99) 双阶段共用**——95% 正好在交界
2. 真机+模拟器都卡 → 排除模拟器性能
3. **按服务器赛季区分**：Z3 组(75001~75006, S5 赛季)五连卡；SA1/AS(S1 体验服)同设备同时段 2 秒过

## 登录加载后半段结构（LOGIN_LOAD）

```
enterGame flow: ...BIRTH_TAG → LOAD_DATA(等服务器17个请求) → INNER_NEWBIE
  → loadScene (enterGame/base.lua:288)
     LOAD_COMMON_ASSET  weight 10  同步加载地形贴图+Apply
     LOAD_SCENE_CHUNK   weight 70  chunkLoader 分块异步，OnChunkLoadingDataChanged 推进
     LOAD_RSG           weight 20  资源地分批，curBatch==totalBatch 才 finish
     三任务全完 → tryDoCallback → finishLoginLoading
  → LOAD_MAINUI (enterGame/base.lua:757)
     loadMainUI() 创建 MAIN_UI → 等 onPanelRelease("LOGIN_LOAD")
     → RELEASE_LOGIN_LOAD = 成功出口
```

进度数学：`0.65 + 0.30 × Σ(weight×progress)/Σweight`。卡 95% ≈ CHUNK 剩 1~2 块没完成（0.945~0.95）或已进 LOAD_MAIN_UI 爬行。

## 排查过程（含走过的弯路，弯路知识也有用）

**第一步：login.log 会话筛查（核心手段）**。按「LOAD_MAINUI 之后有无 RELEASE_LOGIN_LOAD」二分 12 个会话：LOAD_MAINUI 有 = 场景 chunk 已排空、LOAD_SCENE 正常；RELEASE 无 = **卡点在 loadMainUI()/等 LOGIN_LOAD 释放**。同时按服务器/版本分组：Z3(S5)×287 全卡，SA1(S1)×287 正常，Z3×283(10-28) 正常 → 嫌疑锁定 286/287 patch 的 S5 资产。

**弯路**：先按"chunk 资源加载静默失败"挖了 C# 全链（挖出的结构性弱点见"已知问题"），机制成立但不是本次根因——本次能打出 LOAD_MAINUI，场景加载根本没卡。

**第二步：error.log 定音**。三份错误栈完全一致（每次重启登录 Z3 必炸一次）：

```
System.NullReferenceException
  at map.WorldDataManager+QuadTreeNode.SplitTree → WorldDataManager.Initialize
Lua 链: c_login_ok → login/base.lua:399 (USER_DATA_MGR.getInst():setServerInfo)
  → globalMgr register(mgrType:25) 首次 New
  → s5/module/userDataMgr.lua:8 map.WorldDataManager.Initialize(mapDataReq.asset)
```

**第三步：代码定位 null 点**。WorldDataManager.cs NRE 只可能两处：`foreach (City city in cities)`(mapData.citys==null) 或 `city.mapData.cityExtents`(某城市子资产引用丢失)。**对照排除代码差异**：s1 与 s5 的 userDataMgr.lua:7-8 一字不差（每赛季都有），差的只是资产：`CONST.SEASON_PATH.WORLD_ASSET` = `assets/res/scene/map/world_5/world_5.asset`（s1 用 world_1 正常）→ **资产数据损坏，非代码 bug，非服务端问题**。

**放大机制**（解释为什么卡 95% 而不是报错）：NRE 被 Lua 错误链吞掉（只进 error.log）打断 login/base.lua:399 之后的初始化；且 New 失败 = USER_DATA_MGR 没注册进 globalMgr → 后续每次 `getInst()` 都重新 New 重新炸 → 其中一次炸断主界面创建链 → LOGIN_LOAD 面板永不释放 → 卡 95% 无提示。

## 解决方案（导师执行）

```
11-18 11:06  r403595 打包批次产出坏 world_5.b（文件级 svn log 可见，这是真正带入版本）
11-19 03:25  热更 287 发布（1588 文件，含坏资产）
11-19 03:42~ Z3 玩家卡 95%
11-19 04:41  r404312 SVN 反向合并回退 world_5.b + 重打热更 → 解决
```

关键点：**清数据/重装无效**（与 holyStele 案例相反！）——CDN 源文件就是坏的，重下还是坏的。唯一修复 = 换回好资产再热更。

## SVN 单文件回退 SOP（导师操作逆向 + TortoiseSVN 知识）

- **提交粒度 ≠ 回退粒度**：在单个文件上操作 reverse merge 只影响该文件（导师 r404312 变更集里只有 world_5.b 一行 Modified）
- **文件级 Show log 只列"真正改过该文件"的提交**——目录级提交（打包批次动别的文件）不会出现；导师 message 里的 `400723-400722` 倒序区间来自 Merge 向导手填参数（对应 `svn merge -r 400723:400722`），数字是打包批次号，与文件真实变更版本(403595)不一定对应，**看效果别纠结数字**
- 三种操作与 message 格式对照：

| 操作 | 底层命令 | 自动 message |
|------|---------|--------------|
| log 里选中 → "Revert changes from this revision(s)" | `svn merge -c -R1 -c -R2` | `Reverse merged revision(s) R1, R2`（逗号） |
| log 里选中 → "Revert to this revision" | `svn merge -r 当前:选中` | `A-B` 倒序区间（会丢弃之后所有改动，危险） |
| Merge 向导手填倒序区间 | `svn merge -r A:B` | `Reverse merged revision(s) A-B from ...` |

- 值日生推荐路径：文件 Show log → `svn diff -c <版本> <文件>` 验证确实是那笔改的（只读） → 选中 → Revert changes from this revision → commit → makePatch 2 增量 → uploadPatch → 后台配置。merge/commit 写操作留给有权限的导师
- **回退 ≠ 删除**：删资产后 loadAssetSync 返回 null，Lua 侧 `.asset` 照样炸且炸得更早，还影响 chunkLoader 等其他使用方
- "Stop on copy/rename" 勾选时 log 停在分支创建点，取消勾选可看主线更早历史

## 真机日志获取（安卓/iOS）

- 物理路径：`{persistentDataPath}/Data/`，login.log 与 error.log 同目录（error.log 也是 Lua 写的：globalFuncForEngine.lua Lua 栈 + luaError.cs 转发的 C# Error/Exception，不是 Unity Player.log）
- 安卓：`adb pull /sdcard/Android/data/com.userjoy.str/files/Data`；MuMu 模拟器自带文件管理器(root)直进或 `adb connect 127.0.0.1:16384`；实时看 C# 错误用 `adb logcat | grep -iE "assetbundle|Unity"`
- iOS：Xcode → Devices and Simulators → 选 app → Download Container → 显示包内容 → AppData/Documents/Data/；或"文件"App（依赖打包是否开 UIFileSharing）
- **坑**：gameMain.lua:193 启动时 login.log/error.log 超 500KB 清空——**复现后先拷日志再重试**；error.log 每次启动只记前 10 条 CS 错误（globalFuncForEngine.lua:202 csErrCnt>10）

## 涉及文件（本次零代码改动，纯排查）
| 角色 | 路径 |
|------|------|
| 流程节点/进度 | base/module/enterGame/base.lua:288(loadScene)/353(CHUNK任务)/757(LOAD_MAINUI) |
| 进度面板 | base/panel/loading/loginLoad.lua:1-10(阶段表)/208(权重表) |
| 地图块加载 | base/module/sceneMap/chunkLoader.lua:104-140(checkLoadChunk)/303(getLoadingChunkTbl) |
| 世界数据初始化(炸点) | s{N}/module/userDataMgr.lua:7-8 + Assets/csharp/external/map/WorldDataManager.cs:43-98 |
| 资产路径 | s{N}/module/const.lua `CONST.SEASON_PATH.WORLD_ASSET` |
| 分支源码 | d:/y11/client/branch/script_branches/2026_11_11/source/（1111 分支本地镜像，加载链与主线行号一致） |

## 已知问题（已核实事实，未修属项目决策）
- WorldDataManager.SplitTree 对 mapData.citys / city.mapData 无判空（WorldDataManager.cs:55/58），坏资产时裸 NRE
- userDataMgr.lua:8 Initialize 结果未校验，失败静默
- chunkLoader.lua:113-130 资源回调里 CreateArea(obj) 无判空；assetRequest.cs:100 `if (assetWrap != null)` 失败时 Lua 回调不触发且无日志（assetWrap.cs 另两条失败路径会带 obj=nil 回调）
- Login.lua:296 `__DEBUG__ACCOUTN_LOGIN__DATA` 未初始化，onLoginAccountFinish(bSuc=true) 必报 attempt to index nil（error.log 01:41:55 实证，与本卡死无关的小 bug）

## 关联
- 上一案：[login_patch_2026-11-17_verify_stuck_holystele.md](login_patch_2026-11-17_verify_stuck_holystele.md)（卡"检验资源合法性"，清数据可救）vs 本案（卡 95%，清数据不可救需换资产）——两案合看覆盖登录全链两大卡点
