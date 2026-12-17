---
name: blender-district-massing
description: 从统一的米制蓝图（site_layout.json）在 Blender 4.2+ / 5.x 中低成本构建大规模建筑群（古城、大学校园、历史园林、产业园区）：涵盖地形路网、含内院开洞的白模体块验收、单建筑 <=250 行模块化拆分、自动化几何拓扑 QA 审计与四时天光预设。
---

# 大规模建筑群 Blender 模块化建模与白模门禁（Stage 3）

将上千栋建筑塞进单个几千行的 Python 脚本会导致上下文雪崩、坐标反复错位和无法定位的材质崩溃。本技能综合了 `blender-campus-3d`、`DUT-Modeling` 与 `yuanmingyuan` 的工程实践，可将整座园区或古城的建模 Token 开销降低 **85%–90%**。

## 五条架构准则

1. **模块化单文件边界**：
   - `src/01_terrain_roads.py`：地形网格、道路、水体与广场基底；
   - `src/02_massing_blocks.py`（或直接调用附带脚本 `scripts/build_site_massing.py`）：全场地含内院天井镂空的白模体块；
   - `src/templates/archetypes.py`：`tier == "standard"` 的重复建筑原型生成器（按开间、层数、坡顶/内院顶参数化生成并共享网格材质）；
   - `src/buildings/<id>.py`：`tier == "hero"` 的核心地标独立构建脚本，**单文件控制在 250 行以内**；修改某一栋地标只重跑对应模块；
   - `src/assemble.py`：一键总装出母版 `build/Master.blend` 与网页端压缩模型 `build/world_draco.glb`。
2. **六大标准 Blender Collection**：
   - `01_Terrain_Roads`、`02_Water_Hydrology`、`03_Hero_Landmarks`、`04_District_Buildings`、`05_Courtyards_Walls`、`06_Foliage_Props`（方便在视口一键隐藏高面数花木或单独导出碰撞层）。
3. **内院孔洞真实几何裁切**：
   - 遇到带 `holes` 的合院或古罗马天井住宅，必须使用 2D 多边形带洞三角化（`bpy.ops.mesh` / `bmesh` + Boolean `DIFFERENCE` 或 2D Curve `2D` fill mode）直接生成贯通内院，严禁把天井盖成实心顶块。
4. **后台进程安全调用**：
   - 始终在独立后台启动 Blender 并启用异常退出码，避免污染用户已打开的窗口：
     ```bash
     blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
       -P <skill_dir>/scripts/build_site_massing.py -- \
       --layout build/site_layout.json --out build/Master_Massing.blend
     ```
5. **白模视觉门禁 + 自动化几何 QA**：
   - 白模完成后先跑 `scripts/inspect_blend_qa.py` 检查悬空、穿地、零面积退化面与面数预算，再渲染 1 张正北无畸变正射俯视图 + 1 张四向斜鸟瞰图（NE/NW/SE/SW）与 `verify_layout.svg` 逐区叠对，确认无漏楼、无连廊接反后再进入单栋精修。

## 标准执行流程

### Step 1：一键从 `site_layout.json` 构建含内院的白模母版

附带的 `scripts/build_site_massing.py` 利用 Blender 原生 2D 闭合曲线填充（`curve.dimensions = '2D'`）天然支持**任意数量内院孔洞（Atria / Courtyards）的高性能精确镂空挤出**，无需脆弱的布尔运算：

```bash
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P <skill_dir>/scripts/build_site_massing.py -- \
  --layout build/site_layout.json \
  --out build/Master_Massing.blend \
  --render-ortho build/ortho_massing_check.png
```

### Step 2：运行无头 Blender 场景 QA 审计

```bash
blender -b --factory-startup --disable-autoexec build/Master_Massing.blend \
  --python-exit-code 1 -P <skill_dir>/scripts/inspect_blend_qa.py -- \
  --report build/qa_report.json --max-tris 5000000
```

### Step 3：分级替换与四时天光着色

- 当 `src/buildings/<hero_id>.py` 精修完成后，在总装阶段按建筑 `id` 移除 `04_District_Buildings` 中对应的基础挤出白模，挂载至 `03_Hero_Landmarks`，杜绝重面闪烁（Z-fighting）。
- 启用 `AgX` 色彩管理（`Medium High Contrast`）与 `ShaderNodeTexSky (MULTIPLE_SCATTERING)` 物理天空，按需切换四种标准光影氛围：`morning`（清透晨光 36°）、`sunset`（金色斜阳 11° 长阴影）、`overcast_rain`（湿润低粗糙度反光路面 + 室内暖光）、`historical_dusk`（暮色天光 + 火把/油灯暖橙点光源）。详见 [`references/collections-and-lighting.md`](references/collections-and-lighting.md)。

### Step 4：双轨导出交付

- **影视轨**：保留完整 Cycles 材质、细分与粒子植被的 `Master.blend`；
- **WebGL 漫游轨**：烘焙程序化节点纹理至 PBR 贴图集，调用 `bpy.ops.export_scene.gltf(..., export_draco_mesh_compression_enable=True)` 导出轻量化 `.glb` 交由 `cinematic-to-freeroam-webgl` 接管。
