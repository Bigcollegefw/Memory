---
project: hero_sample
date: 2026-07-12
seasons: s1/s1001（拜师系统仅这两个赛季有 autcode HeroSample.lua；FightDefendTroopEdit 全赛季存在但互斥逻辑依赖 DATA_HERO_SAMPLE）
description: 驻防编队 FightDefendTroopEdit 添加主公卡↔拜将卡互斥拦截，TroopEdit 确认已覆盖驻防无需改动
related_projects:
  - project_hero_sample
  - project_hero
---

# 拜师系统 (s1/s1001) - 驻防编队主公卡↔拜将卡互斥拦截

## 本次任务

在 FightDefendTroopEdit（驻防编队）添加与 TroopEdit（普通编队）相同的主公卡↔拜将卡互斥逻辑。确认 TroopEdit 现有逻辑已通过 `TROOP_DATA_MGR:findPosByHeroType` 覆盖驻防编队（pos=99），无需额外改动。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 改 | `s1/panel/FightDefendTroopEdit.lua` | 两处改动：① `onComDeployHeroCardTouchEnd` 中 hitPos 计算提前并传入 check；② `checkCanClickComDeployHeroCard` 加 targetPos 参数 + 主公卡↔拜将卡互斥拦截 |
| 改 | `s1001/panel/FightDefendTroopEdit.lua` | 同上（代码结构完全一致） |
| 不改 | `s1/panel/troop/TroopEdit.lua` | 现有互斥逻辑已覆盖驻防（见下方分析） |

## 关键分析

### 为什么 TroopEdit 不需要改

TroopEdit 的 `checkCanClickComDeployHeroCard` 已有互斥逻辑，通过 `findTFPosByHeroType` → `TROOP_DATA_MGR.getInst():findPosByHeroType()` 搜索所有编队。关键发现：

- 驻防编队存储在 `_troopObjs[99]`（`COMMON_CONST.AREA_DEF_FIDX = 99`）
- `findPosByHeroType` 遍历 `_troopObjs` 全部位置，**不跳过 pos 99**
- 对比 `getTroopObjs(bCheck=true)` 会排除 `AREA_DEF_FIDX`，但 `findPosByHeroType` 不区分

所以 TroopEdit 的 `findTFPosByHeroType(拜将卡)` 已经能搜到驻防编队中的卡。

### FightDefendTroopEdit 的具体改动

**改动 1** — `onComDeployHeroCardTouchEnd` 函数中：

删除 1086-1090 行（旧的 hitPos 计算），在 1071 行之前插入新的 hitPos 计算，并改为传 `hitPos` 作为第4参数：

```lua
-- 插入在 line 1071 之前：
local hitPos = self._edit_pos
if bInMoving and hitIdx then
    hitPos = IDX_2_POS[hitIdx]
end

if not self:checkCanClickComDeployHeroCard(heroType, true, nil, hitPos) then
```

**改动 2** — `checkCanClickComDeployHeroCard` 函数（1285行）：

签名加 `targetPos`，在 `busy` 检查和 `return true` 之间插入互斥逻辑（完全复制 TroopEdit 的写法）：

```lua
function clsPanel:checkCanClickComDeployHeroCard(heroType, bTips, cbFunc, targetPos)
    -- ... 现有逻辑 ...
    
    -- 新增：
    elseif DATA_HERO_SAMPLE.getSampleHTypeByHeroType(heroType) then
        local sampleHType = DATA_HERO_SAMPLE.getSampleHTypeByHeroType(heroType)
        local sampleFPos, sampleTPos = self:findTFPosByHeroType(sampleHType)
        if sampleFPos and (sampleTPos ~= curTPos or sampleFPos ~= targetPos) then
            tryShowTips(38628)
            return false
        end
    elseif DATA_HERO_SAMPLE.isSampleHType(heroType) then
        local heroTypes = DATA_HERO_SAMPLE.getHeroTypesBySampleHType(heroType)
        if heroTypes then
            for _, ht in ipairs(heroTypes) do
                local htFPos, htTPos = self:findTFPosByHeroType(ht)
                if htFPos and (htTPos ~= curTPos or htFPos ~= targetPos) then
                    tryShowTips(38628)
                    return false
                end
            end
        end
    end
```

两个 `findTFPosByHeroType` 都通过底层 `TROOP_DATA_MGR:findPosByHeroType` 搜索所有编队（含驻防 pos 99），自然完成了跨场景的互斥。

### 拦截 ID

- **38628**: 主公卡↔拜将卡互斥提示（与 TroopEdit 共用）
- **33461**: 英雄已在编队中（已有，不改）

## 注意事项

- FightDefendTroopEdit 和 TroopEdit 的 `findTFPosByHeroType` 实现完全一致：都是先调 `TROOP_DATA_MGR:findPosByHeroType`，再 fallback 到当前 proxy
- `targetPos` 传入时机必须**在 hitPos 确定之后、check 调用之前**，否则拖拽替换同槽位时无法放行
- `targetPos` 为 nil 时的兜底：`fpos ~= nil and (tpos ~= curTPos or fpos ~= targetPos)` 中 targetPos=nil 时 `fpos ~= targetPos` 永远为 true，默认拦截（安全）
- s1001 代码结构完全相同，同样缺少互斥逻辑
- 其他编队系列面板（BanditTroopEdit、ArenaTroopEdit、MysticDoorTroopEdit、WuChaoTroopEdit）可能也缺少互斥逻辑，WuChaoTroopEdit 已有部分相关代码，但不在本次范围

## 关联文件

| 角色 | 路径 |
|------|------|
| 直接修改 | `s1/panel/FightDefendTroopEdit.lua` |
| 直接修改（同改）| `s1001/panel/FightDefendTroopEdit.lua` |
| 参考模板 | `s1/panel/troop/TroopEdit.lua` (已有完整互斥逻辑) |
| 驻防代理 | `s1/module/FightDefendTroopEditProxy.lua` |
| 编队数据管理 | `s1/module/troop/troopDataMgr.lua` (findPosByHeroType, AREA_DEF_FIDX) |
| 拜师数据 | `autocode/Season/s1/HeroSample.lua` |
| 常量 | `s1/common/const.lua` (AREA_DEF_FIDX=99) |
