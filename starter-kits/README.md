# 三维世界与开放漫游启动套件（`starter-kits/`）

本目录提供可直接运行或作为新项目脚手架的轻量化 Three.js / WebGL2 启动工程：

## 1. [`stanford-campus-toolkit/`](stanford-campus-toolkit/)（MIT · 官方完整版）

源自 `stanfordsimulator.com/skill/campus-toolkit.zip`，适合**千栋级建筑规模的校园、古城街区与现实地图开放世界**：

- `tools/fetch_campus.py`：传入任意经纬度边界框，从 OpenStreetMap Overpass 抓取建筑轮廓、道路、植被与地形并烘焙为紧凑 JSON；
- `src/buildings.js` & `src/look.js`：250m 街区分块合批建筑网格 + 单共享程序化立面着色器 + 双色调天光与地平线雾；
- `src/terrain.js` & `src/player.js`：CPU/GPU 双端一致的双线性插值地形高程、二维建筑轮廓碰撞与距离驱动步态相位的第三人称漫游角色；
- `src/landmarks/`：供多子 Agent 并行挂载独立手写精修地标的注册接口；
- `src/debug.js`：暴露给无头 AI Agent 截图自检与 GPU 帧耗时测试的窗口调试接口。

**本地启动：**
```bash
cd starter-kits/stanford-campus-toolkit
python3 tools/serve.py
```

---

## 2. 复原影片无缝切入开放世界样板（[`../skills/cinematic-to-freeroam-webgl/assets/freeroam-handoff-starter/`](../skills/cinematic-to-freeroam-webgl/assets/freeroam-handoff-starter/index.html)）

本仓库原创（MIT），专为**庞贝 AD 79、圆明园等「历史复原时间倒流开场影片 → 片尾或任意时刻观众一键接管自由漫游」**场景设计：

- 内置「放映模式 ↔ 自由漫游」四元数三次缓动平滑相机交接状态机（支持 `?t=秒数` 深链直达机位）；
- 内置「遗址残垣现状 ↔ 历史盛期复原」同机位三维生长实时切换拉杆与日影时辰控制；
- 内置保留门洞开口（`portals`）与前厅蓄水池内院（Atrium & Impluvium）的二维墙壁线段胶囊碰撞。

**本地启动：**
```bash
python3 -m http.server 8420 --directory skills/cinematic-to-freeroam-webgl/assets/freeroam-handoff-starter
```
