---
name: spatial-gis-ingestion
description: 从 OpenStreetMap Overpass、ArcGIS FeatureServer（如庞贝古城 PBMP 考古 GIS）、GeoJSON/CAD 或 DEM 高程数据构建统一米制三维场地底座（site_layout.json）与 2D 矢量叠画核验图。当需要重建整座古城、大学校园、历史街区或园区，并在写任何 3D 建模代码前锁定真实地理坐标、内院孔洞、门洞朝向、路网与地形高程时使用。
---

# 空间 GIS 底座采集与米制蓝图门禁（Stage 1）

大规模三维重建最昂贵的返工来自「未锁定二维平面就写三维代码」「把内院天井挤成实心石块」以及「Blender 与 Three.js 坐标轴镜像错位」。本技能在进入 Blender 或 WebGL 之前生成唯一的空间事实源 `site_layout.json` 并通过 2D 矢量核验门禁。

## 核心铁律

1. **先锁 2D 蓝图，再进 3D 建模**：未生成并核验 `site_layout.json` 与 `verify_layout.svg` 前，严禁编写建筑几何脚本。
2. **统一局部米制原点与右手系转换**：
   - 选场地最具标志性的中心（如古城广场中心、校园主轴中点、宫殿主殿台明中心）作为地理原点 `(origin_lon, origin_lat)`，局部坐标 `(0, 0, 0)`，单位严格为**米（m）**。
   - `site_layout.json` 平面坐标统一存储为 `x_east`（向东为正）与 `y_north`（向北为正）：
     - **Blender（Z-up 右手系）**：`(X, Y, Z) = (x_east, y_north, elevation_m)`
     - **Three.js / WebGL（Y-up 右手系）**：`(X, Y, Z) = (x_east, elevation_m, -y_north)`（即 `+X` 向东、`+Y` 向上、`-Z` 向北 / `+Z` 向南）。严禁随意翻转 X 轴导致碑刻文字与建筑平面镜像！
3. **保留内院孔洞（Courtyard Holes）与门洞标记**：
   - 古罗马庭院住宅（Domus Atrium / Peristyle）、中式合院、回字形教学楼的占地多边形必须保留 `holes`（内环孔洞），严禁只取外环把天井封死。
   - 若数据源含门牌/门洞字段（如庞贝 GIS 的 `PRIMARY_DOOR` / `SECONDARY_DOOR` 或 OSM `entrance=*`），同步写入建筑元数据供碰撞体开洞使用。
4. **剔除碎屑与简化折点**：用约 `0.25–0.5 m` 容差简化冗余共线折点，剔除面积 `< 4 m²` 的测绘碎屑（独立纪念碑/祭坛除外）。

## 按数据源选择接入管线

| 场景类型 | 首选空间数据源 | 调用脚本 / 方法 |
|---|---|---|
| **考古遗址 / 政府测绘开放图层**（如庞贝古城 1,164 栋建筑） | ArcGIS REST FeatureServer / GeoJSON | `python3 scripts/fetch_arcgis_footprints.py --service-url <layer_url> --out site_layout.json` |
| **现代大学校园 / 城市街区 / 现代园区** | OpenStreetMap (Overpass API) + 卫星底图 | `python3 scripts/fetch_osm_site.py --bbox south,west,north,east --out site_layout.json` |
| **无矢量数据的历史古建群**（如 1860 年前圆明园局部） | 历史舆图/样式雷图档 + 现代遗址卫星图配准 | 以现代遗址水岸/台基控制点标定 `meters_per_px`，描点输出符合 `schemas/site_layout.schema.json` 的蓝图 |
| **地形高程（DEM / LiDAR）** | AWS Terrarium Tiles / Copernicus GLO-30 / USGS 3DEP | 详见 [坐标投影与地形插值规范](references/coordinate-and-dem-pipeline.md) |

## 标准执行步骤

### 1. 拉取矢量轮廓并投影至局部米制

**示例 A：拉取 ArcGIS FeatureServer（以庞贝 PBMP 建筑图层为例，支持分页与 bbox 裁剪）**

```bash
python3 <skill_dir>/scripts/fetch_arcgis_footprints.py \
  --service-url "https://services.arcgis.com/2gdL2gxYNFY2TOUb/arcgis/rest/services/PBMP_NavMap2_BLD/FeatureServer/0" \
  --bbox "14.4825,40.7480,14.4875,40.7515" \
  --name "Pompeii Forum District" \
  --out build/site_layout.json
```

**示例 B：拉取 OpenStreetMap 校园或街区数据**

```bash
python3 <skill_dir>/scripts/fetch_osm_site.py \
  --bbox "38.8750,121.5200,38.8850,121.5350" \
  --name "Campus Core" \
  --out build/site_layout.json
```

### 2. 补充建筑分级（80/20 原则）与高程基座

在 `site_layout.json` 中为建筑标注 `tier`：
- `"hero"`（3–12 栋核心地标，如神庙、剧场、主图书馆、宫门）：后续交由多 Agent 独立文件 1:1 精修；
- `"standard"`（普通街坊住宅、教学楼、商铺）：按建筑原型模板（Archetype）与共享立面材质批量生成；
- `"ruin"`（残垣/考古基址）：保留低矮残墙高度与断口材质；
- `"prop"`（树木、喷泉、碑刻、路灯）：按点位或区域规则实例化散布。

每栋建筑计算 `ground_z`（外轮廓处地形中位高程）并赋予水平基座（Level Pad / 台明），防止斜坡上房门悬空或陷入地面。

### 3. 生成 2D 矢量叠画核验图（阶段门禁）

```bash
python3 <skill_dir>/scripts/render_layout_svg.py \
  --input build/site_layout.json \
  --out build/verify_layout.svg
```

检查 `verify_layout.svg`：
- 指北方向、比例尺（如标准 400m 跑道外径约 `175–180 m`，古罗马广场开间与文献尺度一致）是否准确；
- 内院天井是否正常镂空（非实心填充）；
- 路网、水系与建筑外墙是否存在异常穿插；
- 确认无误后冻结 `site_layout.json`，移交 `evidence-architectural-reasoning` 或 `blender-district-massing`。

## 参考资料与数据结构

- 统一场地 JSON Schema：[`schemas/site_layout.schema.json`](schemas/site_layout.schema.json)
- 局部米制投影、CPU/GPU 双线性地形高程同步与数据许可规范：[`references/coordinate-and-dem-pipeline.md`](references/coordinate-and-dem-pipeline.md)
