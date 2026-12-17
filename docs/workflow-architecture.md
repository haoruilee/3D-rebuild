# 通用 AI 3D 重建端到端架构与双轨交付体系

本仓库将「现代校园/城市数字孪生」与「历史文化遗产复原」两条看似不同的路线，收敛为一套统一的 **7 阶段模块化 Agent Skills 管线**。核心设计哲学只有一句话：**用真实地理/考古矢量锁死二维平面，用证据分级约束建筑结构，用多 Agent 单文件隔离并发精修，最终实现 4K 电影级叙事与 60 FPS 开放世界自由漫游同源双轨交付。**

## 端到端七阶段数据流

```mermaid
flowchart TD
    subgraph S1["Stage 1 · spatial-gis-ingestion"]
        A1["OSM Overpass / ArcGIS FeatureServer / CAD"] --> A2["site_layout.json (米制原点 + 内院孔洞 + 门洞)"]
        A3["AWS Terrarium / Copernicus / LiDAR DEM"] --> A2
        A2 --> A4["verify_layout.svg (2D 叠画门禁)"]
    end

    subgraph S2["Stage 2 · evidence-architectural-reasoning"]
        A4 --> B1["史料 / 测绘图 / 地面实拍图清点"]
        B1 --> B2["reconstruction_plan.json (CONFIRMED / INFERRED / CONJECTURAL / HOLD)"]
    end

    subgraph S3["Stage 3 · blender-district-massing"]
        A2 --> C1["01_terrain_roads.py + 02_massing_blocks.py"]
        C1 --> C2["Master_Massing.blend + inspect_blend_qa.py"]
    end

    subgraph S4["Stage 4 · parallel-landmark-refinement"]
        B2 --> D1["dispatch_landmarks.py (4-9 个子 Agent 无冲突派单)"]
        C2 --> D1
        D1 --> D2["单地标独立脚本 + 同机位 A/B 滑动审片"]
    end

    subgraph S5["Stage 5 · heritage-restoration-cinematics"]
        D2 --> E1["中西古建模数 / PBR 连续风化 / 水系植被风场"]
        E1 --> E2["State_Ruins <-> State_Restored 时间倒流 4K 成片"]
    end

    subgraph S6["Stage 6 · cinematic-to-freeroam-webgl"]
        D2 --> F1["Draco / Meshopt GLB + 200m 街区合批立面 Shader"]
        E2 --> F2["premiere_poses.json 逐帧机位与 FOV 同步"]
        F1 --> F3["Three.js 60fps 漫游：入画行游 / 回到影片 / 古今切换"]
        F2 --> F3
    end

    subgraph S7["Stage 7 · real2sim-3dgs-pbr (可选实景增强)"]
        G1["摄影测量 / LiDAR / 3DGS (.ply/.splat)"] --> G2["去阴影 PBR 网格 + CoACD 碰撞体"]
        G2 --> D2
    end
```

## 为什么这套管线能节省 85%–90% Token 并消除返工？

| 传统“一镜到底 Prompt 直出”痛点 | 本仓库结构化 Skills 解决方案 |
|---|---|
| 盲猜建筑坐标，写到第 20 栋楼发现全区挤不下或路网穿模 | **Stage 1 二维门禁**：未输出 `verify_layout.svg` 并核准前禁止写 3D 几何代码 |
| 把整座城市写进单个 3,000 行脚本，改一扇门重读全量上下文 | **Stage 3/4 单文件自治**：普通楼走模板合批，核心地标单文件 `<= 250` 行，子 Agent 零共享文件写冲突 |
| 简单外轮廓挤出把合院天井、古罗马前厅封成实心方块，门画在墙上走不进去 | **全链路孔洞与门洞一等公民**：从 `site_layout.json` 的 `holes` & `portals` 直通 Blender 2D Curve 镂空与 WebGL 门洞线段碰撞体 |
| AI 凭建筑风格刻板印象胡乱拼凑异代构件，或没读到图片却编造细节 | **Stage 2 证据分级**：强制区分 `CONFIRMED / INFERRED / CONJECTURAL / HOLD`，未读成功的图严禁引用 |
| 影片归影片、网页小游戏归小游戏，两套资产割裂 | **Stage 5/6 同源坐标契约**：Blender `(+X East, +Y North, +Z Up)` 与 Three.js `(+X East, +Y Up, -Z North)` 严格无镜像映射，片尾秒级接管镜头 |
