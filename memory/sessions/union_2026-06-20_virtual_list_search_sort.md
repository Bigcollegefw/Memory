---
project: union
date: 2026-06-20
seasons: s1~s9 通用
description: 联盟成员面板虚拟列表搜索排序联动，以及创建分组面板多数据结构关系修复
related_projects:
  - project_union
---

# 联盟 (s1~s9 通用) - 虚拟列表搜索排序联动 + CreateGroup 数据修复

## 本次任务

梳理 UnionMember 和 UnionCreateGroup 中虚拟列表的搜索/过滤/排序联动逻辑，修复 UnionCreateGroup 在搜索态下操作数据（添加/移除/排序）时的多个 bug。

## 改动文件

| 操作 | 文件路径 | 说明 |
|------|----------|------|
| 研究 | `s6/panel/unionMember/UnionMember.lua` | 参考正确模式（setItemNum + itemRenderer 联动、sortList 搜索态判断） |
| 修改 | `s6/panel/unionMember/UnionCreateGroup.lua` | 修复 btnAdd/btnDel 搜索态数据操作 bug、sortList 搜索态排序 bug |

## 关键决策

### 1. 虚拟列表数据与视图分离模式

- **模式**: `setItemsNum(N)` 只告诉列表总数，`itemRenderer` 回调里通过 `self._sortMemList[i+1]` 取具体数据
- **搜索过滤**: 将渲染数据源替换为过滤后的列表，再 `setItemsNum` 即可，渲染自动跟随
- **排序**: 通过 `hasSearchText()` 判断操作过滤后列表还是全量列表

### 2. UnionCreateGroup 五个数据结构职责及不变量

| 结构 | 定位 | 读写性 |
|------|------|--------|
| `_leftList` | 左列表完整数据（所有不在组内的成员） | 可写 |
| `_rightList` | 右列表完整数据（当前组内成员） | 可写 |
| `_searchLeftList` | `_leftList` 的搜索过滤视图 | 重建生成 |
| `_oldRightTbl` | 初始右列表快照（userId→true），标记原始成员不可删 | 只读 |
| `_addMemList` | 本次新增的 userId 列表，btnConfirm 提交时使用 | 可写 |

- **核心不变式**: `_searchLeftList` ⊆ `_leftList`，`_leftList` ∩ `_rightList` = ∅
- **同步规则**: 任何修改 `_leftList` 的操作后，必须调用 `updateSearchList()` 重建 `_searchLeftList`

### 3. btnAdd：搜索态下不能按 display index 删除

- **选了**: 按 userId 循环查找后从 `_leftList` 删除
- **原因**: 搜索态下 `idx` 来自 `_searchLeftList`（过滤后列表），直接用 `table.remove(_leftList, idx+1)` 会删错人

### 4. btnDel：只需加 updateSearchList，不需要改 remove

- **选了**: `table.remove(self._rightList, idx + 1)` 保持不变
- **原因**: `_rightList` 没有搜索视图，`idx` 直接对应 `_rightList` 下标，始终正确。只需在 `table.insert(self._leftList, info)` 后加 `updateSearchList()` 刷新搜索视图

### 5. sortList：搜索态排序修复

- **选了**: 搜索态排序 `_searchLeftList` 并写回；非搜索态排序 `_leftList` 并写回
- **原因**: 原代码始终排序 `_leftList`，但搜索态渲染用的是 `_searchLeftList`，导致搜索态排序不生效
- **注意**: 排序后写回时必须区分目标，不能把搜索结果覆盖到 `_leftList`（会丢数据）

### 6. btnSearch 统一用 updateList()

- **选了**: `btnSearch` 改用 `updateList()` 替代 `createComL()`
- **原因**: `updateList()` 是本面板唯一刷新入口，其他操作都调它。用 `createComL()` 单独刷新将来容易漏逻辑

### 7. btnCreate vs btnConfirm 数据流

- **btnCreate（创建新分组）**: 取 `filterRMemList()` → 遍历 `_rightList` 全员 userId → 调 `s_create_union_group`。**不使用** `_addMemList`
- **btnConfirm（往已有分组追加成员）**: 取 `_addMemList` 增量 userId → 调 `s_set_union_group`。`_addMemList` 就是为此设计的增量列表

## 可复用模式

### 虚拟列表搜索+排序正确模板

```lua
-- 注册虚拟列表
list:virtualize(self, {
    itemRenderer = renderItem,
    defaultUrl = ...,
})
list:setItemsNum(table.size(self._displayList))

-- 渲染回调
function renderItem(self, idx, item)
    local data = self._displayList[idx + 1]  -- idx 从 0 开始
    -- 设置 item 各子组件
end

-- 搜索：重建过滤列表
function updateSearchList()
    if hasSearchText() then
        self._displayList = filter(self._fullList, searchText)
    else
        self._displayList = self._fullList
    end
end

-- 排序：区分搜索态操作
function sortList()
    local list = hasSearchText() and self._displayList or self._fullList
    table.sort(list, comparator)
    if hasSearchText() then
        self._displayList = list    -- 写回搜索列表
    else
        self._fullList = list       -- 写回完整列表
    end
end
```

### 搜索态下操作列表元素：用 userId 定位

```lua
-- ❌ 搜索态下 idx 来自过滤后的显示列表，在完整列表用同一 idx 会错位
table.remove(self._fullList, displayIdx + 1)

-- ✅ 用 userId 在完整列表中查找后操作
for i, v in ipairs(self._fullList) do
    if v.userId == targetInfo.userId then
        table.remove(self._fullList, i)
        break
    end
end
self:updateSearchList()  -- 重建搜索视图
```

## 注意事项

- `UnionMember.lua` 中 `_sortMemList` 身兼两职：既做全量数据源又做排序/过滤后的渲染源，通过 `hasSearchText()` 区分排序目标
- `UnionCreateGroup.lua` 数据分两套（`_leftList` 完整 + `_searchLeftList` 视图），操作时必须同步维护
- `_oldRightTbl` 是快照，btnDel 用 `if not self._oldRightTbl[info.userId]` 判断能否真正移除（原始成员只能隐藏不能删）
- `setItemsNum` 只传数量，具体数据由 itemRenderer 从 `self` 的列表中读取

## 后续工作

- [ ] sortList 中 `self._leftList = list` 覆盖 bug 需修复（搜索态下应写回 `_searchLeftList`）
- [ ] btnSearch 的 `createComL()` 建议换成 `updateList()`

## 关联文件

| 角色 | 路径 |
|------|------|
| 参考实现 | `s6/panel/unionMember/UnionMember.lua` |
| 直接修改 | `s6/panel/unionMember/UnionCreateGroup.lua` |
| 全赛季存在 | s1~s9/panel/unionMember/UnionMember.lua, UnionCreateGroup.lua |
