# 已静态拉取入库的上游开源 3D Agent Skills 合集（`upstream-skills/`）

为方便离线浏览、源码级对比研究与一键挂载，本目录已直接从上游官方发布包及 GitHub 仓库静态拉取了 **12 套采用宽松开源许可（MIT / Apache-2.0）的核心三维重建与空间渲染技能包**（总计包含 **100+ 个独立 `SKILL.md`**，已自动剔除大体积演示动图与渲染结果二进制文件，每个子目录完整保留原项目 `LICENSE` 与署名）。

> 对于未在仓库根目录放置明确 SPDX 开源许可证的上游技能（如《圆明三园·画中行》的 `blender-architectural-restoration`），为保障公共仓库版权合规，仍通过 `python3 tools/sync_upstream_skills.py --fetch blender-architectural-restoration --target vendor/skills` 拉取至本地 `.gitignore` 隔离目录使用。

---

## 目录全景速查表

| 本地目录 | 上游来源 | 许可证 | 包含技能数 | 核心适用方向 |
|---|---|---|---|---|
| [`stanford-campus/`](stanford-campus/) | [stanfordsimulator.com](https://stanfordsimulator.com/world/) · [austinhttps/uncwsimulator](https://github.com/austinhttps/uncwsimulator) | MIT | 2 (`campus-simulator`, `campus-landmarks`) | 1:1 真实地理空间（OSM+DEM）浏览器漫游与 8–9 个子 Agent 并行地标精修 |
| [`blender-campus-3d/`](blender-campus-3d/) | [mmc-cube/blender-campus-3d](https://github.com/mmc-cube/blender-campus-3d) | MIT | 1（附 6 个核心建模/叠图/天气脚本） | 低 Token 校园/园区五阶段 Blender 工作流与四天气一键切换渲染 |
| [`architectural-reconstruction/`](architectural-reconstruction/) | [Ren-ally123/ai-architectural-reconstruction-skill](https://github.com/Ren-ally123/ai-architectural-reconstruction-skill) | MIT | 10（附可执行 `blender-reconstruction-engine`） | 证据分级（`CONFIRMED/INFERRED/UNKNOWN`）、结构分解、参数化引擎与同机位验证 |
| [`unrender/`](unrender/) | [chingswy/unrender](https://github.com/chingswy/unrender) | MIT | 1（附完整 `unrender/` 几何/校验库与 `S0-S5` 阶段手册） | 单张或多张照片分 6 阶段逆向为纯代码 Blender Cycles 照片级场景 |
| [`blueprint/`](blueprint/) | [Nyxera0x/blueprint](https://github.com/Nyxera0x/blueprint) | MIT | 1（附 `kit/`、`tools/` 与三套建筑生成源码） | 2D 户型平面图 / 钢笔草图转逐构件可编辑 Blender 建筑及部件生长影片 |
| [`img2threejs/`](img2threejs/) | [img2threejs/img2threejs](https://github.com/img2threejs/img2threejs) | Apache-2.0 | 1（附完整 45 篇 `grimoire/` 程序化造型法典） | 单张参考图转质量门禁程序化 Three.js 模型与纹理 GLB 清洗 |
| [`threejs-game-skills/`](threejs-game-skills/) | [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | MIT | 10 | Three.js 第三人称操控、跟随镜头、物理引擎选型、AAA 着色器、VFX 与 GPU 剖析 |
| [`blender-53-skills/`](blender-53-skills/) | [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | MIT | 28 | Blender 5.3 硬表面建模、环境套件、Geometry Nodes、3DGS、PBR 烘焙、GLB/USD 导出与 QA |
| [`real2sim-3dgs/`](real2sim-3dgs/) | [Roboparty/gpt-6-astra-real2sim-workflow](https://github.com/Roboparty/gpt-6-astra-real2sim-workflow) | MIT | 4 (`gs-to-pbr-decompose`, `blender-roomkit`, `pi3x-scene-reference`, `real2sim-local-refine`) | 3D Gaussian Splatting (`.ply/.splat`) 分解为可编辑 PBR 网格、UV 贴图与 CoACD 碰撞体 |
| [`threejs-deterministic-pack/`](threejs-deterministic-pack/) | [FreekHeijting/Three.js-Claude-Skill-Package](https://github.com/FreekHeijting/Three.js-Claude-Skill-Package) | MIT | 24 | Three.js WebGL / WebGPU / React Three Fiber / IFC 建筑信息模型查看器与模型优化器 |
| [`mengto-3d-architecture/`](mengto-3d-architecture/) | [MengTo/Skills](https://github.com/MengTo/Skills) | MIT | 13（建筑与空间精选子集） | 模块化建筑、线框生长动画（`3d-construction-sequence`）、测绘扫描、四季更替与超写实水体 |
| [`image-blaster-world/`](image-blaster-world/) | [neilsonnn/image-blaster](https://github.com/neilsonnn/image-blaster) | MIT | 8 | 单张图像拓展为完整可探索三维世界、景深分层与音效 |

---

## 按需挂载任意上游子技能

除了直接安装本库根目录融合提炼的 [`skills/`](../skills/) 七阶段主干技能外，你也可以随时将 `upstream-skills/` 中的任意专项子技能软链到当前项目的 `.claude/skills/` 或 `.agents/skills/`：

```bash
# 示例：同时挂载斯坦福地标精修、Unrender 单图逆向与 3DGS 转 PBR 技能
ln -s "$PWD/upstream-skills/stanford-campus/campus-landmarks" ~/.claude/skills/campus-landmarks
ln -s "$PWD/upstream-skills/unrender" ~/.claude/skills/unrender
ln -s "$PWD/upstream-skills/real2sim-3dgs/skills/gs-to-pbr-decompose" ~/.claude/skills/gs-to-pbr-decompose
```
