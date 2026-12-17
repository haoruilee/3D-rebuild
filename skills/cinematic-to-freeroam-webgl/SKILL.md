---
name: cinematic-to-freeroam-webgl
description: 将 Blender 复原影片或关键帧镜头与 Three.js / WebGL2 开放世界无缝衔接，实现「影片放映到任意时刻或片尾一键接管自由漫游（入画行游 / 回到影片）」及「古今遗址同机位实时切换」。包含大规模建筑区块合批、共享立面着色器、内院门洞通行碰撞、60fps 性能预算与无头 Agent 截图测速接口。
---

# 复原影片无缝接管 Three.js 开放世界漫游（Stage 6）

“当其他人用 AI 复原历史影片时，让观众在时间倒流镜头结束的一刻直接接过缰绳走进这座城市。”
本技能融合了 `YunyueLi/Yuanmingyuan`（`?t=21.25#premiere` 影片与 WebGL 实时机位互切）、`Stanford Simulator`（1,124 栋建筑 60fps 区块合批与双色调天光雾）、`NJU Gulou`（门廊/内院开洞碰撞体分离）与 `yuanmingyuan-reborn`（同机位古今遗址切换）四大核心机制。

## 影片 -> 实时漫游无缝交接（Camera Handoff）架构

要让观众从预渲染 4K 视频（或实时电影运镜）点击「入画行游」或播放结束时**零跳帧**进入自由操控，必须满足四项对齐契约：

1. **同一坐标系与 FOV 制式**：
   - Blender 导出相机轨迹表 `premiere_poses.json` 时，统一转换至 Three.js 右手系 `(x_east, elevation_m, -y_north)`，并显式输出**垂直视场角 `fov_vertical_deg`**（注意 Blender 默认显示水平/传感器焦距，必须换算为垂直 FOV：$2 \arctan(\frac{h_{\text{sensor}}}{2 f})$）。
2. **后台预热与锚点分片加载（District Streaming）**：
   - 视频播放期间，后台 Web Worker / `GLTFLoader`（配 `DRACOLoader` 或 `MeshoptDecoder`）优先加载当前镜头所在街区分片（如广场核心区 `chunk_0_0.glb`），并在离屏或透明底层预编译 Shader（`renderer.compileAsync(scene, camera)`），杜绝切入瞬间卡顿 500ms。
3. **双向位姿交接状态机（`FILM` -> `TRANSITION` -> `FREEROAM`）**：
   - **影片切漫游（入画行游）**：读取当前视频时间戳 `t` 对应的插值位姿 `(pos, quat, fov, sunHour)`，赋给 Three.js 主相机；用 `0.45s` 三次缓动（Cubic Ease-Out）将相机从电影机位平滑过渡至角色肩后/第一人称眼高（`1.70 m`），同时淡出 `<video>` 层并激活键盘/触屏输入；
   - **漫游回影片（回到影片）**：暂存玩家当前漫游坐标，将相机用 `0.5s` 插值回暂停帧位姿，淡入视频继续播放；同样支持通过 URL 参数 `?t=21.25#premiere` 或点击图册照片直达对应空间坐标。
4. **同机位古今状态切换（Ruins <-> Restored）**：
   - 保持相机矩阵与玩家坐标不动，使用全局 uniform `uRestorationProgress`（`0.0 = 现代遗址残垣`，`1.0 = 历史鼎盛复原`）驱动三维球面距离遮罩切换材质与上部复原构件显隐。

## 千栋级古城 / 校园 60 FPS 实时渲染铁律

1. **普通建筑区块合批 + 单共享立面 Shader**：
   - 切勿每栋普通建筑占一个 `Mesh` 和一张贴图（1,100 栋楼 = 1,100+ Draw Calls 会直接拖垮浏览器主线程）。
   - 将普通建筑按 `200m × 200m` 街区分块合并网格（每个区块仅 **1 个 Draw Call** 以支持视锥剔除），通过顶点属性传入楼层高、窗洞间距、墙体/屋瓦调色板索引，在单个共享 Fragment Shader 中程序化绘制窗洞凹影、檐口线与墙裙（庞贝朱红/赭黄灰泥墙裙同理）。
   - 严禁在高频片元着色器中使用基于 `sin()` 的伪随机哈希（实测是移动端与笔记本最大 GPU 热点），改用一张 `64×64` 预烘焙噪声纹理通过 `texelFetch` 采样。
2. **双色调天光与视向地平线雾（Two-Tone Sky-Matched Fog）**：
   - 亮部 = `albedo * sunTint`；暗部 = `albedo * skyCoolMultiplier`（保留材质原有色相，不发灰发黑）；
   - 所有自定义与内置材质末尾统一混入**当前视线方向天空地平线颜色**的距离雾，让远景建筑与天空球自然消融。
3. **三层植被 LOD**：
   - 近处（`< 45 m`）：实例化低多边形树冠网格（`InstancedMesh`，附带每株树色相、明度与缩放随机抖动）；
   - 中景（`45–160 m`）：多角度烘焙公告板（Impostor），用抖动噪声（Dither）交叉淡入；
   - 远景（`> 160 m`）：极简团块剪影。
4. **可走入内院的门洞碰撞结构**：
   - 严禁把整栋建筑外包围盒（AABB）直接当碰撞墙！对带前厅（Atrium）与柱廊内院（Peristyle）的建筑，必须将外环与内院孔洞拆为带门洞缺口（`portals`）的二维墙壁线段集或独立静态三角碰撞体（如 Rapier `TriMesh` / `three-mesh-bvh`），确保玩家能从街道穿过门洞走进内院花园。

## 无头 Agent 必备调试句柄（`window.__WORLD_DEBUG__`）

AI Agent 无法凭空评判没见过的画面。从工程第一天起必须在 `window.__WORLD_DEBUG__` 暴露确定性控制接口：
- `teleport(x, y, z, yawDeg, pitchDeg)`：瞬移至任意建筑或参考照片拍摄点；
- `setMode('film' | 'freeroam')` 与 `setEpochMix(0..1)`：切换影片/漫游及遗址/复原状态；
- `stepFrames(n)`：绕过后台标签页 `requestAnimationFrame` 节流，确定性推进 `n` 帧并渲染；
- `stats()`：返回 `{ drawCalls, triangles, frameTimeMs, webglError }`。

## 随附零构建可运行样板

直接用任意本地静态服务器打开 [`assets/freeroam-handoff-starter/`](assets/freeroam-handoff-starter/index.html)（例如 `python3 -m http.server 8420`），即可体验并复用完整的：
- 电影运镜轨迹自动播放 + 任意时刻点击 **「接过缰绳 · 入画行游」** 无缝平滑切入 WASD 漫游；
- 漫游中随时点击 **「回到影片」** 归位续播；
- **「遗址现状 <-> 公元 79 年复原」** 三维空间波纹同机位实时拉杆切换；
- 带内院天井（Atrium & Impluvium）与门洞开口的精确二维墙壁碰撞及 `window.__WORLD_DEBUG__` 接口。

## 参考资料

- WebGL2/WebGPU 渲染预算、门洞碰撞数学实现与上线前检查清单：[`references/webgl-performance-and-collision.md`](references/webgl-performance-and-collision.md)
