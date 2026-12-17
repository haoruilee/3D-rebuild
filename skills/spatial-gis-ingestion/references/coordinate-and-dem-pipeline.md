# 局部米制投影、高程同步与多引擎坐标契约

## 1. 经纬度到局部米制（Equirectangular / Local Tangent Plane）

对于边长 `< 15 km` 的古城、大学校园或建筑群，使用基于场地中心纬度 $\varphi_0$ 的局部切平面投影即可达到亚分米级精度，且无需引入重型 GDAL 依赖：

$$
R = 6\,378\,137.0\text{ m} \quad (\text{WGS84 赤道半径})
$$

$$
x_{\text{east}} = (\lambda - \lambda_0) \cdot \frac{\pi}{180} \cdot R \cdot \cos\left(\varphi_0 \cdot \frac{\pi}{180}\right)
$$

$$
y_{\text{north}} = (\varphi - \varphi_0) \cdot \frac{\pi}{180} \cdot R
$$

若输入为带投影坐标的考古测绘图层（如庞贝 PBMP 原生 `EPSG:3004` Monte Mario / Italy zone 2），可在请求 ArcGIS REST 接口时显式传入 `outSR=4326&f=geojson` 由服务端完成严密基准面转换，或在本地用 `pyproj` 转回局部原点。

## 2. Blender 与 Three.js 的无镜像确定性映射

| 维度 | `site_layout.json` | Blender (`bpy`, Z-up) | Three.js / WebGL (`Y-up`) |
|---|---|---|---|
| 东西向 | `+x` (East) | `+X` | `+X` |
| 南北向 | `+y` (North) | `+Y` | `-Z` (`+Z` 为正南) |
| 高程向 | `+z` (Elevation) | `+Z` | `+Y` |
| 航向角 / 旋转 | 从正北顺时针 $\theta$ | `rot_z = -theta` | `rot_y = -theta` |

当从 Blender 导出 `.glb` 给 Three.js 时，启用 Blender 官方 glTF 导出器的默认 `+Y Up` 选项，它会自动执行 `(X, Y, Z)_blender -> (X, Z, -Y)_gltf`，与上表**完全等价**，从而确保预渲染镜头与实时 WebGL 机位逐像素重合。

## 3. 地形 DEM 接入与 CPU / GPU 一致插值

1. **推荐免费高程源**：
   - **AWS Mapzen Terrarium Tiles**（全球免 Key，Z13–Z15 PNG 瓦片）：高程解码公式为 `elevation_m = (R * 256 + G + B / 256) - 32768`（参考 `DUT-Modeling` 方案）。
   - **Copernicus GLO-30**（全球 30m）或 **USGS 3DEP**（北美 1m–10m LiDAR DEM）。
2. **双端同一套双线性插值函数**：
   - 将核心区重采样为规则 `2m–5m` 高度图网格，外围背景重采样为 `15m–30m` 网格，并将原点高程归零（`z_origin = 0`）。
   - Three.js 端玩家地面行走、树木落点与顶点着色器必须共享完全一致的双线性插值（Bilinear Interpolation）公式，避免树木悬空或角色脚底陷入斜坡。
3. **建筑水平基座（Level Pad）**：
   - 对每栋建筑轮廓顶点采样地面高程，取**中位数**作为 `ground_z`，并在建筑底部向下延伸 `0.8–1.5 m` 的台基裙脚（Plinth / Podium），消除坡地缝隙。

## 4. 建筑高度推算优先级

当矢量图层缺少直接高度值时，按以下优先级回退并在元数据中记录证据等级：

1. **LiDAR DSM - DTM** 或实测建筑测绘剖面（`CONFIRMED`）；
2. 官方档案/考古报告层数与檐高记录（如 `DUT-Modeling` 抓取的 55 篇校建档案，`CONFIRMED`）；
3. OSM `height` 标签，或 `building:levels * 层高系数 + 女儿墙/台基修正`（现代教学楼约 `3.6–3.9 m/层`，古罗马庞贝砖石住宅底层约 `3.8–4.5 m`、二层约 `3.0–3.4 m`，`INFERRED`）；
4. 高清正射卫星图建筑阴影长度反推相对层高（同一张卫星图内阴影长度与建筑高度严格成正比，`INFERRED`）；
5. 建筑功能原型（Archetype）默认高度（标注为 `CONJECTURAL`，供后续实拍图精修覆盖）。
