---
project: gvg
date: 2026-10-20
seasons: s1(框架原始) + s5(联调运行环境，本次主要改动)
description: s_look_at 视野上报调试指令 + camp/tower 建筑实体接入(s5) + uforce 协议联调排障
related_projects:
  - project_gvg
---

# GVG (s1+s5) - 视野上报调试指令、camp/tower 建筑接入、uforce 联调排障

## 本次任务

服务端打通 1014 切场景后进入实体联调：① 给服务端测 AOI 提供 s_look_at 入口；② 排查"收到 c_flush_gvg_uforce 但部队不显示"；③ 接入 c_flush_gvg_war_camp/tower 建筑显示（仅 s5 改动）。另完成 K-跨服GVG联赛.xlsx 需求分析落盘（见 .claude/requirements/K-跨服GVG联赛.md）。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 新建 | s5/module/gvg/entity/gvgCamp.lua | GVG 大本营实体，prefab=shyt_yingdi，仅模型刷出（参考 mpwCamp 精简） |
| 新建 | s5/module/gvg/entity/gvgTower.lua | GVG 望楼实体，towerIdx 查 Act1065.isCenterTower 选将台/望楼 prefab（pcall 兜底按望楼） |
| 改 | s5/module/gvg/entMgr.lua | **修协议名空格 bug**；加 camp/tower 监听，x/z→srvx/srvz 字段适配 |
| 改 | s5/module/global.lua | EGVG_FORCE 后注册 EGVG_CAMP/EGVG_TOWER |
| 改 | s5/module/gvg/mgr.lua | 注释同步（协议名） |
| 改 | s1/module/gvg/debug.lua | reqLookAt()/setFollowLookAt()/isFollowLookAt()（s5 同名文件已同步，diff=same） |
| 改 | s1/module/gvg/scene.lua | lookAt 上报条件 `notice or GVG_DEBUG.isFollowLookAt()`；setViewPercent 缩放变化时跟随上报（s5 已同步） |
| 改 | base/module/debug/qcdata.lua | gvg▼页加「发送s_look_at(当前视野)」「跟随镜头上报 开/关」 |
| 改 | s1/module/gvg/mgr.lua | 注释同步（协议名） |
| 落盘 | .claude/requirements/K-跨服GVG联赛.md | 需求分析（正式局内=S5 多点 Act1065，图文矛盾待确认2条） |

## 关键决策

### 部队不显示的根因定位：双因素
- **选了**: 修客户端监听 bug + 等服务端调坐标，客户端不换地图
- **原因**: ① s5 entMgr 协议名写成 `"c_flush_gvg_uforce "`（末尾空格）→ 监听根本没挂上；② 服务端坐标系=S5 大世界多点区域（实体坐标 224300,229500），客户端地图 instance_109 边界仅 x∈[71400,178000]/z∈[87800,207300]，超界实体被网格剔除且镜头 calLookAt 钳制拉不过去
- **没选**: 客户端换成大世界 world_5 地图资源（SCENE_RES→CONST.SEASON_PATH.WORLD_ASSET + 边界 3648tile + 初始镜头落实体）——用户拍板服务端后续调整坐标系，客户端暂不换

### camp/tower 的 ETYPE 临时复用多点值
- **选了**: ETYPE_MPW_CAMP=171 / ETYPE_MPW_TOWER=172
- **原因**: 不动 s1/common/const.lua（等服务端维护的原则）；171/172 已在通用表且模型/prefab 与 s5 多点实体同源
- **没选**: 新增 gvg 专用 ETYPE（等服务器在 const 维护，同 ETYPE_GVGFORCE 的处理方式）

### 实体字段适配在 entMgr 监听处做
- **选了**: 监听回调里 `{entityId=info.entityId, srvx=info.x, srvz=info.z, ...}` 构造适配表传 tryCreateEnt
- **原因**: EBASE.clsBase 基类读 oci.srvx/srvz/oci.relation，协议推的是 x/z；适配放监听处，实体类保持与 mpw 版同构

## 可复用模式

### 建筑 flush 协议接入模板（gvgCamp/gvgTower 实例）
```lua
-- entMgr: registerNetEvent("c_flush_gvg_war_camp", function(self, info)
--     self:tryCreateEnt(EGVG_CAMP.clsGvgCamp, {entityId=info.entityId, srvx=info.x, srvz=info.z})
-- end)
-- 实体: EBASE.clsBase:Inherit() → __init__(设_eType+Super) → doAsyncTask → showModel
--   PREFAB_POOL.fetchAsync(path, cb: 判clsObject.isValid → prefab:setPosition(getPosition())
--   → dontDestroyOnLoad → FUNCLIB.updateColliderBox(self, go) → self._rootNode=go)
-- release: _prefab:release() → Super.release
```

### s_look_at 视野上报链（AOI 协商）
```
镜头变化 → scene:lookAt(srvx,srvz,notice) [notice=true 或 GVG_DEBUG.isFollowLookAt()]
→ cameraHandler:getLookAtChunkTbl()  -- 屏幕中心±2~5 chunk(按缩放档) {minx,minz,maxx,maxz}
→ baseScene:sendLookAt → delayReqLookAt(1s 节流: 立即发+窗口内末次补发)
→ for_caller.s_look_at(posList, needEndTag)
```
大世界完整版：chunk 变化时 base.lua:doNotice（含 0.1s 合并/7 次强制刷）+缩放档变化触发；乌巢/gvg 精简版只有进场/重连 lookAt(...,true) 两处。

### 排查"协议收到但实体不显示"的检查顺序
1. qcinit 的 ____Maker 打印只证明 netpconf 解出协议，**不证明业务监听挂上**——核对 registerNetEvent 的协议名字符串（空格/大小写）
2. 实体坐标是否在当前地图边界内（网格外不渲染、镜头 clamp）
3. 实体 __init__ 依赖字段是否齐（缺 userName 不崩但空名；sType 非法查表 nil 解引用崩）

## 注意事项

- **registerNetEvent 协议名末尾多空格不报错但监听失效**（本次 s5 entMgr 实例），复制协议名后注意首尾
- gvg 场景协议只在 **s5** netpconf 注册（s5/common/protocol/gvg_war/：c_flush_gvg_uforce/c_flush_gvg_war_camp/c_flush_gvg_war_tower + srv_gate/c_gate_enter_gvg）；s1 的 gvg_war/ 只有战队 19 对
- **s5/module/gvg/ 是从 s1 复制的完整一套**，s5 环境运行 s5 的——改 s1 不影响 s5 运行时行为，联调改 s5
- gvg_uforce 字段：有 standIdx/matchEff/rangeEff（**rangeEff 是字符串**"-1"，用时转数字）没有 userName/groupId（名字条空、getGroupId()=nil）；sType 必须是 autocode/Soldier.lua 的合法 id（1105=5级大戟士），非法值 getSoldierKindByType 内 `sInfo.Kind` 直接崩
- heroInfoList.posId 负值体系：-1=统帅(HERO_FIGHT_ID)/-2=先锋(HERO_VID1)/-3=谋略(HERO_VID2)，与 autocode/Position.lua 站位表 key 对齐，正数=兵位
- relation=1=RELA_SELF(己方绿)；FUNCLIB.isRelationSelf 判选中/攻击菜单
- 建筑模型 prefab：大本营 shyt_yingdi、望楼 shyt_wanglou、中心点(龙骧将台) shyt_jiangtai（资产 assets/res/unit/builds/wilds/…）
- Act1065 表 Build 分页 id 与 gvg towerIdx 同源（12 存在）；isCenterTower 不容错（info=nil 崩），外部调用要 pcall

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | s5/module/gvg/{entMgr,mgr}.lua、s5/module/gvg/entity/{gvgCamp,gvgTower}.lua、s5/module/global.lua |
| 直接修改(s1侧) | s1/module/gvg/{debug,scene,mgr}.lua、base/module/debug/qcdata.lua |
| 参考模板 | s5/module/scene/entity/activity/act1065/{mpwCamp,mpwTower}.lua |
| 实体基类 | s5/module/scene/entity/base.lua（EBASE.clsBase） |
| 坐标换算 | s5/common/func.lua（convertSrvToChunk chunkWidth=chunkToTile(9)*tileWidth(1500)=13500 服务端单位、大世界 3648tile） |
| 协议 | s5/common/protocol/gvg_war/c_flush_gvg_uforce.pto 等；common/protocol/entity/s_look_at.pto |
| 地图边界 | s5/module/gvg/scene.lua minx/maxx（instance_109 临时） |

## 已知问题（中性陈述，是否处理属项目决策）

- 服务端 gvg 实体坐标按 S5 大世界多点区域坐标系推送，超出客户端 instance_109 地图边界，实体模型不显示（网格剔除+镜头钳制）；服务端计划后续调整坐标系，客户端暂不换地图
- gvg_uforce 推送不含 userName/groupId，部队名字条显示空名、getGroupId() 返回 nil，敌我判断不受影响（走 relation）
- ETYPE_MPW_CAMP/TOWER(171/172) 为 gvg 建筑 eType 的临时值，与 s5 多点玩法共用
