---
project: login_patch
description: 登录热更补丁客户端链路：btnEnter→tryLogin→PATCH_UPDATE 八状态机/一文件一zip的CDN补丁体系/downPatchRec断点缓存/md5校验自愈机制/双日志排查法
---

# 登录热更补丁 login_patch (全赛季 s1~s10 + s1001 通用)

> 全部代码在 `base/` 层（base/panel/login + base/module/client_os + base/panel/PatchUpdate + base/panel/loading/loginLoad），跨赛季共享。打包上传侧（makePatch/uploadPatch/CDN 后台）见 [project_duty_pack.md](project_duty_pack.md)，本文件只管客户端侧。

## 核心调用链（点"开始游戏"之后）

```
Login.btnEnter (Login.lua:738)
 └ tryLogin (Login.lua:629, 协程按序过闸)
    checkServerPassword → checkDownSeasonFile(下seasonFileInfo)
    → checkDoPatch(:407 版本/fileInfo md5 变了→建PATCH_UPDATE+doPatch)
    → checkDoSeasonPatch(赛季资源差异→弹37170→PATCH_UPDATE)
    → CHECK_TOKEN → checkSeasonVersion(换赛季→reInitNetWork)
    → CONNECT_SERVER → doLogin
```

## 热更补丁体系（一文件一 zip）

- 粒度：**一个变更文件 = 一个 zip**，增量只下 md5 变了的文件
- CDN URL：`{cdn}/patch/{version}/{dir}/{md5}_{文件名}.zip`（constructFileNameWithMd5 funclib.lua:694 + genDownUrl patch.lua:275；`assets/` 前缀替换为 `platform_res/{平台}/assets/`）
- 客户端落盘链：`downPatchPath/原路径.zip`（断点记录 downPatchRec.dat，30 个一批写）→ 解压 `unzipPatchData/` → md5 逐文件校验 → 复制 `patchData/` → **patchData 文件加载时优先于安装包 StreamingAssets**
- 例外：seasonFileInfo 无服务器 md5 时明文 .lua 下载；fileInfo_pc.zip 永远 zip

## 两个进度面板（易混淆）

| 面板 | 文件 | 驱动 | 文案 |
|------|------|------|------|
| PATCH_UPDATE（热更） | base/panel/PatchUpdate.lua | HOOK→`PanelState`控制器8态 | 语言表 11170~11174（11173=检验资源合法性） |
| LOGIN_LOAD（登录loading） | base/panel/loading/loginLoad.lua | setProgressStage 8阶段 | 语言表 39025~39031（正在检查游戏更新...） |

FGUI 组件树：`.claude/fgui_hierarchy/Loading.md`

## 双日志排查法（关键）

| 日志 | 位置 | 内容 |
|------|------|------|
| login.log | `gameData/login.log`（print_log.lua:22 追加写） | doPatch end sumSize/downedCnt → startUnzipPatchFile → onUnzipFileFinish → patchFinish(成功出口) / checkMd5 failed(失败出口，带文件名+双侧md5) |
| error log | Unity 侧（PC: AppData/LocalLow/<公司>/<产品>/Player.log 或游戏目录 error.log） | **Lua 错误只在这里**，login.log 不记 |

死卡判定：缺哪个出口日志就死在哪；PATCH_UPDATE 的"..."点动画还在动=Lua 流程断，冻住=主线程堵原生调用。

## 已知薄弱点（结构性的，排查时优先怀疑）

1. `isFileDowned` (patch.lua:78) 不校验 zip 内容完整性——坏 zip + 匹配的 downRecTbl 记录 = 永久缓存命中，唯一可靠清除 = 删 gameData（=btnClean，Login.lua:788，删 `三國群英傳：策定九州_Data\Data` 文件夹等效）
2. `decompressToDirectory` (patch.lua:245) 返回值不检查，解压失败无日志
3. patch.lua:167 校验失败分支 `string.format` 遇 nil md5 抛异常，掐断 37553 弹窗+清缓存自愈链（详见 session）
4. 下载写 `.zip_temp` 再改名，杀软实时扫描可致 sharing violation；小文件多的补丁（几百 KB 级 zip）最易触发
5. 登录后半段静默失败链：WorldDataManager.SplitTree 对 citys/city.mapData 无判空（坏地图资产裸 NRE）；chunkLoader 资源回调 CreateArea(obj) 无判空；assetRequest.cs 失败时 Lua 回调可能不触发且无日志

## 登录加载后半段（LOGIN_LOAD，热更之后进游戏的链路）

```
INNER_NEWBIE → loadScene 三任务加权(COMMON_ASSET 10/SCENE_CHUNK 70/RSG 20)
  → LOAD_MAINUI(创建主界面) → 等 onPanelRelease("LOGIN_LOAD") → RELEASE_LOGIN_LOAD=成功出口
```

- 阶段表 loginLoad.lua:1-10，权重表 :208；进度 = 0.65 + 0.30×加权完成比，文案 39025~39031（「正在載入遊戲資源...」为 LOAD_SCENE/LOAD_MAIN_UI 双阶段共用）
- **卡点二分法**：login.log 里 LOAD_MAINUI 无 = 卡场景加载；有但 RELEASE_LOGIN_LOAD 无 = 卡主界面创建/加载页释放
- 赛季世界地图资产：`s{N}/module/const.lua CONST.SEASON_PATH.WORLD_ASSET`（assets/res/scene/map/world_{N}/world_{N}.asset），由 s{N}/module/userDataMgr.lua:7-8 在 c_login_ok 后首次 getInst 时同步加载并初始化四叉树——**资产损坏时 NRE 被吞、UI 无提示卡 95%，且清数据无效（CDN 源就是坏的），只能 SVN 回退资产重打热更**
- 真机日志：`{persistentDataPath}/Data/`（login.log+error.log 同目录，error.log 也是 Lua 写的含 C# 转发错误）；安卓 adb pull /sdcard/Android/data/<包名>/files/Data；iOS Xcode Download Container；**超 500KB 启动清空、CS 错误每次启动只记 10 条——复现后先拷再重试**

## 相关会话
- [login_patch_2026-11-17_verify_stuck_holystele.md](../sessions/login_patch_2026-11-17_verify_stuck_holystele.md) — 卡"检验资源合法性"全案：holySteleData 坏 zip 四层原因链 + 玩家自救话术 + 排查方法论（清数据可救）
- [login_patch_2026-11-21_world5_asset_stuck_95.md](../sessions/login_patch_2026-11-21_world5_asset_stuck_95.md) — 卡"正在載入遊戲資源..."95% 全案：world_5 资产损坏 NRE 被吞 + SVN 单文件回退 SOP + TortoiseSVN 三种回退操作对照 + 真机日志获取（清数据不可救）
