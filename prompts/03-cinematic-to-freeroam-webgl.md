# Prompt 03 · 从复原影片无缝接管 Three.js 开放世界自由漫游

适用于构建「先看一段震撼的时间倒流复原镜头，镜头落定后观众直接按键走进古城/校园自由探索，并支持古今同机位切换」的 WebGL 交互应用：

```text
请使用 skills/spatial-gis-ingestion、skills/parallel-landmark-refinement 和 skills/cinematic-to-freeroam-webgl，基于 build/site_layout.json 构建【项目名称，例如：Pompeii AD 79 Interactive World】浏览器端 1:1 开放世界三维漫游应用。

必须满足以下工程与体验规格：

1. 影片 -> 自由漫游零跳帧交接（入画行游）：
   - 参考 skills/cinematic-to-freeroam-webgl/assets/freeroam-handoff-starter 的位姿状态机，支持开场时间倒流运镜（或预渲染视频 + premiere_poses.json 时间轴同步）。
   - 用户可在任意时刻点击「接过缰绳 · 入画行游」（或在片尾自动交接），通过 0.5 秒平滑四元数与位置插值将相机交接给角色操控；随时可点「回到影片」续播，支持 URL ?t=秒数 直达机位。

2. 同机位古今状态实时切换：
   - 提供「遗址现状 <-> 历史盛期复原」实时进度拉杆与日影时辰滑块，保持当前相机视角不跳变。

3. 真实可走入的内院与门洞碰撞：
   - 普通街坊建筑按 200m 区块合批并使用单共享程序化立面着色器（禁用高频片元 sin() 哈希）；核心地标分派独立子 Agent 建模（单栋 <= 20,000 tris，<= 3 draw calls）。
   - 严禁用粗糙外包围盒封死建筑！所有带门洞（portals）的前厅（Atrium）与柱廊花园（Peristyle / 合院天井）必须在碰撞结构中真实留出通行门宽，让玩家可以从街道推门走进院落内部。

4. 性能门禁与无头自检：
   - 暴露 window.__WORLD_DEBUG__（teleport, setMode, setEpochMix, stepFrames, stats）。
   - 在无头浏览器中验证核心出生点帧耗时 <= 10ms（稳 60 FPS）、console 零报错、gl.getError() === 0，并在界面显著位置标注地图/考古数据源署名。
```
