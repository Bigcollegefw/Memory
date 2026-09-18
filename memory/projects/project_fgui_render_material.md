---
project: fgui_render_material
description: FGUI 渲染材质时序：setTexture 不同步挂材质、新面板首帧整面板无材质窗口、NGraphics/MaterialManager 材质链、Debug.Break 抓帧调试法
---

# FGUI 渲染材质时序 NGraphics (全项目通用)

> 2026-09-16 建立。源自钓鱼 Act1105 背景视频偶发黑屏排查（实验定案），结论是 FairyGUI 框架级机制，任何面板都适用。源码基于本仓库 FairyGUI 副本。

## 核心机制：材质从 null 起步，每帧更新时才挂

**NGraphics 构造只创建 MeshRenderer，不赋任何材质**（NGraphics.cs:88-114）：

```csharp
public NGraphics(GameObject gameObject) {
    meshFilter = gameObject.AddComponent<MeshFilter>();
    meshRenderer = gameObject.AddComponent<MeshRenderer>();   // ← 无材质
    ...
}
```

材质赋值在**每帧显示树更新链**上（NGraphics.cs:535 Update，613-617 赋值）：

```
每帧: DisplayObject.Update (DisplayObject.cs:1675)
      → graphics.Update(context, alpha, grayed)
        → _material = _manager.GetMaterial(matFlags, blendMode, clipId)  // MaterialManager 按 flags 取共享材质
        → if (!ReferenceEquals(_material, meshRenderer.sharedMaterial))
              meshRenderer.sharedMaterial = _material                     // ← 材质在这里才挂
```

matFlags 由 grayed/clipped/stencil/blendMode 等拼出，材质是 MaterialManager 池化的共享实例（非每控件独有）。

## GLoader.setTexture 的同步链不碰材质

GLoader.cs:345-368 texture setter：`this.url = null; _content.texture = value; UpdateLayout();`——只设纹理引用和几何，**MeshRenderer.sharedMaterial 保持原状**（新面板即 null）。所以 Lua 侧任何"setTexture 完立即显示"的期待都差至少一帧。

## 推论：新面板首帧整面板隐形窗口

面板创建帧里（PANEL.create → 组件树实例化 + InitFunc 全同步），**所有控件材质都是 null**；本帧显示树更新已过/不覆盖新建对象 → 渲染时整个面板一个 mesh 都不画。下一帧 Update 跑到 → 全控件材质同帧挂上 → 出现。

- 时长 1~3 帧：60fps 下 16~33ms 无感——这是全项目每个面板每次打开的常态，八年没人当问题；
- **创建帧是重帧（面板构建/spine/特效/GC 拖到 100~300ms）时窗口被拉长 → 肉眼可见**；
- 表现特征：面板"整体"缺席（按钮/进度条/背景全不在），唯独 3D 内容正常——**spine/GoWrapper 走 Unity 3D 渲染自带材质，不经过 FGUI 材质链**；
- 大面积背景类面板（如全屏视频）缺失对比度最高、最易被感知；按钮缺失无感——"同病不同症"。

## 纹理生命周期（共享 NTexture 安全性）

- GLoader.Dispose（GLoader.cs:55-67）对 setTexture 进来的纹理只调 `FreeExternal`；**extGLoader 的 FreeExternal 只释放 url 加载请求**（extGLoader.cs:16-23）→ setTexture 的 NTexture 不被销毁，面板反复销毁重建安全；
- NTexture referenceCount==0（未启用引用计数，本项目现状）时 SetTexture 不 Ref/Unref → 无计数误减风险；
- 应用：视频 RT 的 NTexture 可建一次挂 `video._nTexture` 缓存复用（Act1105 已实施），省重帧构造 + GC。

## 治理对号（两个窗口别混）

| 窗口 | 成因 | 时长 | 治法 |
|------|------|------|------|
| 首帧隐形 | 材质下一帧挂，Lua 侧无解 | 1~3 帧（重帧拉长可见） | **转场渐入**（面板"从无到有"自洽）；垫底图治不了它——垫底图自身也首帧隐形 |
| 资源未就绪 | 纹理/视频 prepare 没完成 | 到就绪为止 | 垫底图/预加载（把就绪开销挪到无感时间窗） |

## 调试法：Debug.Break 抓帧（已验证好用）

- `UnityEngine.Debug.Break()`：SLua 已绑定（RenderPipeline/slua/LuaObject/Custom/Lua_UnityEngine_Debug.cs:1009 addMember Break_s），Lua 直接 `UnityEngine.Debug.Break()`；
- 语义：请求 Editor **下一帧暂停**，打包后空操作（线上安全）；
- 用法：怀疑点之后立刻调用（如 InitFunc 末尾），暂停后到 Inspector 看渲染状态（Materials 空/纹理引用/组件树）——比手按 Ctrl+P 卡时机精确得多；
- 挂事件回调里可自动卡到特定事件帧（如视频 loopPointReached：goNode `setLoopCallback`，底层 `+=` 追加不覆盖 MGR 原回调）；
- 验证"窗口只有 1 帧"：Break 挪到下一帧（createOnceTimer ~0.05s），看材质是否恒已挂上。

## 相关会话

- [act1105_fishing_2026-09-16_video_bg_blackscreen_material_window.md](../sessions/act1105_fishing_2026-09-16_video_bg_blackscreen_material_window.md) — 发现现场：全屏视频背景偶发黑屏 → Debug.Break 定格黑屏帧 → GLoader Materials 空 → 按钮同验 → 定案
