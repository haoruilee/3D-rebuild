# Third-Party Notices & Upstream License Audit

本仓库原创的通用 3D 重建 Skills（`skills/*`）、工具脚本（`tools/*`）、数据结构（`schemas/*`）与技术文档采用 [MIT License](LICENSE) 开源。

本仓库索引或通过 `tools/sync_upstream_skills.py` 按需拉取的上游开源项目、社区 Skills、提示词档案与地理空间数据源保留各自原作者权利与许可证。商业项目落地前请逐项核查下游资产授权。

---

## 1. 上游 Agent Skills 与建模工具包许可证核查

| 项目 / Skill | 来源地址 | 核查许可证 | 说明与核验备注 |
|---|---|---|---|
| `campus-simulator` / `campus-landmarks` / `campus-toolkit` | [stanfordsimulator.com](https://stanfordsimulator.com/world/) · [austinhttps/uncwsimulator](https://github.com/austinhttps/uncwsimulator) | **MIT** | 官网 `campus-toolkit.zip` 内含 `MIT License (Copyright (c) 2026 Stanford Simulator contributors)`；已逐字节核验官网 `campus-simulator/SKILL.md` (13,078 B) 与 `campus-landmarks/SKILL.md` (7,748 B) 同 GitHub 社区镜像完全一致。同时要求保留风格差异化与 `© OpenStreetMap contributors` 署名。 |
| `blender-campus-3d` | [mmc-cube/blender-campus-3d](https://github.com/mmc-cube/blender-campus-3d) | **MIT** | 5 阶段低 Token 校园/园区 Blender 建模工作流及辅助脚本。 |
| `ai-architectural-reconstruction-skill` | [Ren-ally123/ai-architectural-reconstruction-skill](https://github.com/Ren-ally123/ai-architectural-reconstruction-skill) | **MIT** | 含 `architectural-reasoning`、`architectural-knowledge-base`、`blender-reconstruction-engine` 等 10 个子 Skill。 |
| `unrender` | [chingswy/unrender](https://github.com/chingswy/unrender) | **MIT** | 参考照片逆向生成纯代码 Blender Cycles 场景工作流。 |
| `blueprint` | [Nyxera0x/blueprint](https://github.com/Nyxera0x/blueprint) | **MIT** | 户型图 / 手绘草图 / 参考图转可编辑 Blender 建筑与生长动画。 |
| `threejs-game-skills` | [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | **MIT** | 含 `threejs-gameplay-systems`、`threejs-aaa-graphics-builder`、`threejs-debug-profiler` 等 10 个 Three.js 游戏与交互 Skills。 |
| `blender-skills` | [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | **MIT** | Blender 5.3 专业管线 28 个模块化 Skills（含 `blender-gaussian-splats`、`blender-export-pipelines`、`blender-asset-qa` 等）。 |
| `img2threejs` | [img2threejs/img2threejs](https://github.com/img2threejs/img2threejs) | **Apache-2.0** | 单图转程序化可编辑 Three.js 模型及纹理 GLB 清洗管线。 |
| `gpt-6-astra-real2sim-workflow` | [Roboparty/gpt-6-astra-real2sim-workflow](https://github.com/Roboparty/gpt-6-astra-real2sim-workflow) | **MIT** | 含 `gs-to-pbr-decompose`、`blender-roomkit`、`pi3x-scene-reference`、`real2sim-local-refine`。 |
| `Three.js-Claude-Skill-Package` | [FreekHeijting/Three.js-Claude-Skill-Package](https://github.com/FreekHeijting/Three.js-Claude-Skill-Package) | **MIT** | 24 个确定性 Three.js WebGL / WebGPU / IFC / 物理开发 Skills。 |
| `MengTo/Skills` (`agent-skills/3d/*`) | [MengTo/Skills](https://github.com/MengTo/Skills) | **MIT** | 含 `3d-modular-buildings`、`3d-construction-sequence`、`3d-survey-scan`、`3d-virtual-tour` 等。 |
| `image-blaster` | [neilsonnn/image-blaster](https://github.com/neilsonnn/image-blaster) | **MIT** | 图像到三维空间构建技能集（`image-blast-3d`、`image-blast-world`）。 |
| `blender-mcp` | [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) | **GPL-3.0** | Blender 双向 MCP 控制服务端；作为外部独立进程调用，本仓库不捆绑其 GPL 源码。 |
| `sculta` | [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | **GPL-3.0** | 面向 AI Agent 的纯 Rust 轻量三维建模引擎；仅索引外链。 |
| `blender-architectural-restoration` | [yuanyang749/yuanmingyuan](https://github.com/yuanyang749/yuanmingyuan) | **未声明根目录开源许可** | 《圆明三园·画中行》随仓公开了 `SKILL.md` 与 `blender-architectural-restoration.zip`，但仓库未放置标准 SPDX `LICENSE` 文件。本仓库**不直接复制分发其代码**，仅提供方法学归纳与指向原作者仓库的按需拉取入口。 |

---

## 2. 代表性重建工程与提示词库许可证核查

| 项目 | 来源地址 | 核查许可证 | 备注 |
|---|---|---|---|
| `DUT-Modeling`（大连理工大学） | [ruihong1109-ctrl/DUT-Modeling](https://github.com/ruihong1109-ctrl/DUT-Modeling) | **代码 MIT / 原创资产 CC BY 4.0** | 地图数据源自 `© OpenStreetMap contributors` (ODbL 1.0)；校名与校徽归大连理工大学所有。 |
| `gulou`（南京大学鼓楼校区） | [wang-jiahao/gulou](https://github.com/wang-jiahao/gulou) | **代码 MIT** | 原创代码采用 MIT，第三方资产见其 `THIRD_PARTY.md` 与 `docs/asset_sources.md`。 |
| `YunyueLi/Yuanmingyuan` | [YunyueLi/Yuanmingyuan](https://github.com/YunyueLi/Yuanmingyuan) | **GPL-3.0-or-later** | 自编程序采用 GPL-3.0-or-later，媒体与字库权利见其 `NOTICE.md`。本仓库仅做架构分析与外链引用。 |
| `yuanmingyuan-reborn` | [DegeninBtc/yuanmingyuan-reborn](https://github.com/DegeninBtc/yuanmingyuan-reborn) | **MIT** | 远瀛观与大水法古今同机位 Three.js 交互复原。 |
| `yuanmingyuan-reconstruction` | [linxMeng23/yuanmingyuan-reconstruction](https://github.com/linxMeng23/yuanmingyuan-reconstruction) | **未声明开源许可** | 仅作案例索引与外链引用，不复制源码。 |
| `awesome-gpt-6.3-astra-blender` | [JackChen-me/awesome-gpt-6.3-astra-blender](https://github.com/JackChen-me/awesome-gpt-6.3-astra-blender) | **CC0-1.0** | 索引库采用 CC0-1.0；各收录 Prompt 署名归原创作者（如数字生命卡兹克、流形涌现等）。 |
| `awesome-astra-3d` | [carpentry-liu/awesome-astra-3d](https://github.com/carpentry-liu/awesome-astra-3d) | **站点代码 MIT** | 第三方作品、视频、图片与提示词归原作者所有。 |

---

## 3. 地理空间与考古测绘数据合规要求

1. **OpenStreetMap (OSM)**：凡使用 Overpass API 或 `.osm` 轮廓数据的衍生网页、导览图与交互沙盘，必须在界面或文档显著位置标注 `© OpenStreetMap contributors`（遵循 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)）。
2. **高程与地形瓦片（DEM）**：Mapzen Terrain Tiles (AWS Open Data)、Copernicus GLO-30、USGS 3DEP 按各自上游开放数据条款署名。
3. **庞贝考古 GIS 与测绘数据（PBMP & Pompeii Perspectives）**：
   - [Pompeii Bibliography and Mapping Project (PBMP)](https://websites.umass.edu/pbmp/) 及其公开的 [ArcGIS FeatureServer (`PBMP_NavMap2_BLD`)](https://services.arcgis.com/2gdL2gxYNFY2TOUb/arcgis/rest/services/PBMP_NavMap2_BLD/FeatureServer) 底图源自庞贝考古管理部门（Parco Archeologico di Pompei）CAD 测绘与麻省大学阿默斯特分校 Eric Poehler 团队研究。
   - [Pompeii Perspectives](https://pompeiiperspectives.org/index.php/project-final-summary) 丰饶街（Via dell'Abbondanza）测绘图像与点云受限于学术与文化遗产许可。
   - **合规准则**：本仓库不捆绑或二次分发 PBMP 原始矢量坐标数据；仅提供实时 REST API 拉取转换脚本。用于商业发行、游戏售卖或公开商业展映前，必须向 Parco Archeologico di Pompei 及对应学术项目组核实商业授权。
