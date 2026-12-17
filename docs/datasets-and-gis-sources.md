# 开放地理空间（GIS / DEM / LiDAR）与考古测绘数据源指南

高质量三维重建的起点不是建模软件，而是找到**自带真实平面轮廓、高程与门牌属性的空间矢量数据**。本指南汇总了通用全球开放 GIS 接口与考古遗产专用测绘数据源。

---

## 一、全球通用开放三维底座数据源

| 数据类别 | 数据源名称 | 覆盖范围与精度 | 获取方式与许可要求 |
|---|---|---|---|
| **建筑轮廓 / 路网 / 水系 / 树木** | [OpenStreetMap (Overpass API)](https://overpass-api.de/) | 全球；校园与城区常含 `height`、`building:levels`、`roof:shape` 及内院 `multipolygon` | 免 Key；调用 `skills/spatial-gis-ingestion/scripts/fetch_osm_site.py`；须署名 `© OpenStreetMap contributors` (ODbL 1.0) |
| **全球大规模建筑轮廓补充** | [Overture Maps Foundation (`buildings` theme)](https://overturemaps.org/) | 全球 23 亿+ 建筑轮廓（融合 OSM、Microsoft、Google Open Buildings 与 Esri 数据） | Parquet / GeoJSON 按 bbox 拉取；适合 OSM 缺失轮廓的地区 |
| **全球免费地形高程瓦片** | [Mapzen Terrain Tiles (AWS Open Data)](https://registry.opendata.aws/terrain-tiles/) | 全球 `z1–z15` Terrarium PNG 瓦片（中纬度约 `5–15 m`） | 免 Key 直连 `s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`；`DUT-Modeling` 同款方案 |
| **全球 30m 数字地表模型** | [Copernicus DEM GLO-30](https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model) | 全球 30m 规则网格 | 开放免费，适合远景山脉轮廓（如维苏威火山背景山脊或校园远山） |
| **高精度机载激光雷达（LiDAR）** | [OpenTopography](https://opentopography.org/) / [USGS 3DEP](https://www.usgs.gov/3d-elevation-program) / 欧洲各国国家地理院（如意大利 [ Tinitaly / Geoportale Nazionale](http://www.pcn.minambiente.it/)） | `0.5m – 2m` DTM / DSM | DSM 减 DTM 可直接得到每栋建筑屋脊高度与单株树冠位置 |
| **CC0 物理材质与 HDR 天空** | [Poly Haven](https://polyhaven.com/) / [ambientCG](https://ambientcg.com/) | 4K/8K CC0 石材、灰泥、红陶瓦、铺路石 PBR 贴图与实拍天空 HDR | **CC0 公有领域**，支持 API 按名称自动缓存到本地（参考 `Blueprint` 工作流） |

---

## 二、庞贝古城（Pompeii）现成 GIS 与测绘数据实测字典

庞贝是全世界极少数**已经拥有完整公开建筑级 GIS 矢量轮廓与海量街景测绘档案**的古代城市遗址，无需凭空手绘城市地图：

### 1. Pompeii Bibliography and Mapping Project (PBMP) · 1,164 栋建筑矢量图层

- **项目主页**：[Pompeii Bibliography and Mapping Project (UMass Amherst, Eric Poehler)](https://websites.umass.edu/pbmp/)
- **ArcGIS FeatureServer 接口（实测在线可查询）**：
  `https://services.arcgis.com/2gdL2gxYNFY2TOUb/arcgis/rest/services/PBMP_NavMap2_BLD/FeatureServer/0`
- **图层实测技术元数据**：
  - 图层名：`PBMP_BLD_City_Poly_002`（几何类型：`esriGeometryPolygon`，单页最大返回 `MaxRecordCount: 1200`）
  - 原生空间参考：`WKID 102092 / EPSG:3004`（Monte Mario / Italy zone 2）；通过 REST 参数 `outSR=4326&f=geojson` 可直接由服务端实时转换为标准 WGS84 GeoJSON 多边形（完整保留内院 Atrium / Peristyle 孔洞环！）。
  - 核心属性字段字典：
    - `LOCATION_ID` / `GIS_ID`：庞贝标准考古分区门牌编号（Regio, Insula, Doorway，如 `VII.9.1`）；
    - `NAME`：建筑考古学通用名称（如 `Temple of Jupiter`、`House of the Faun`、`Macellum`）；
    - `FCLASS_NAME` / `FCLASS_ALIAS`：空间要素分类；
    - `PRIMARY_DOOR` / `SECONDARY_DOOR`：主入口与次入口编号（可直接用于推断立面正门朝向与碰撞体门洞位置！）；
    - `FUNCTION_ESCHEBACH`：Eschebach 权威庞贝城市功能分类（神庙、浴场、剧场、住宅 Domus、面包房、热食店 Thermopolium 等，可直接映射为建筑高度与屋顶原型 `archetype`！）；
    - `IMG_Link1` .. `IMG_Link8`：关联考古实拍参考图链接。

- **一键拉取并转局部米制 `site_layout.json` 命令**：
  ```bash
  python3 skills/spatial-gis-ingestion/scripts/fetch_arcgis_footprints.py \
    --service-url "https://services.arcgis.com/2gdL2gxYNFY2TOUb/arcgis/rest/services/PBMP_NavMap2_BLD/FeatureServer/0" \
    --name "Pompeii Archaeological City" \
    --out build/pompeii_layout.json

  python3 skills/spatial-gis-ingestion/scripts/render_layout_svg.py \
    --input build/pompeii_layout.json \
    --out build/pompeii_verify.svg
  ```

### 2. Pompeii Perspectives · 丰饶街高精度测绘档案

- **项目总结页**：[Pompeii Perspectives — Via dell'Abbondanza Final Summary](https://pompeiiperspectives.org/index.php/project-final-summary)
- **数据价值**：覆盖庞贝东西向主干道丰饶街（Via dell'Abbondanza）沿街立面的 **13,000+ 个全站仪/激光测量控制点**与 **5,000+ 张高分辨率正射立面拼图及实拍照片**，是 Stage 2（证据分级）与 Stage 4（多 Agent 并行精修沿街商铺、选举涂鸦与神龛立面）的黄金标尺。

### 3. 授权合规提醒

PBMP 建筑轮廓底图源自意大利庞贝考古管理部门（Parco Archeologico di Pompei）提供的 CAD 测绘资料及学术团队数字化成果。个人技术验证与学术原型可直接通过公开 REST 接口实时拉取（请勿将原始全库矢量打包上传为公共商业资产包）；进入商业发行或公开商业展映前，须向 Parco Archeologico di Pompei 及数据权利方核实正式授权。
