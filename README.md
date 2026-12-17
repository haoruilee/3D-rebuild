# 3D-Rebuild · 通用 AI 3D 重建 Agent Skills 与开源工程素材库

将**真实地理 / 考古 GIS 数据、证据分级古建考据、Blender 4K 电影级渲染**与 **Three.js / WebGL2 60 FPS 开放世界自由漫游**整合为一套标准化的 AI Coding Agent 技能仓库（兼容 Claude Code、Codex、Cursor、Antigravity 与 Gemini CLI）。

无论是复刻一座 **1,100+ 栋建筑的大学校园**，还是复原 **公元 79 年的庞贝古城 / 1860 年前的圆明园**，都可以按同一套「先锁二维米制底座 → 证据分级拆解 → 多 Agent 单文件并发精修 → 影片结束无缝接管自由漫游」管线推进。

---

## 快速安装与使用

### 1. 安装本库内置的 7 大核心 3D 重建 Skills

使用社区 `skills` CLI 按需挂载，或用随附零依赖脚本一键安装到本地 Agent 目录（`.claude/skills`、`.agents/skills` 或 `.cursor/skills`）：

```bash
# 方式 A：通过 npx skills 安装整个仓库或指定技能
npx skills add haoruilee/3D-rebuild

# 方式 B：克隆本仓库并一键安装 / 软链 7 个核心技能
git clone https://github.com/haoruilee/3D-rebuild.git
cd 3D-rebuild
python3 tools/sync_upstream_skills.py --install-core --target ~/.claude/skills
```

### 2. 直接使用已静态集成入库的 104 个上游开源 3D Skills 与启动套件

本仓库已直接将 **12 套采用宽松开源许可（MIT / Apache-2.0）的上游三维技能包（共 104 个 `SKILL.md`，连同总计 111 个技能）**、**斯坦福官方校园漫游启动套件**以及 **79 条 GPT-6.3 Astra 原始 3D 提示词（CC0）** 静态拉取入库，无需二次联网即可在仓库内直接查阅或软链挂载：

- **上游开源技能合集（104 个子技能）**：[`upstream-skills/`](upstream-skills/README.md)（含斯坦福官方 `campus-simulator` / `campus-landmarks`、`blender-campus-3d`、`architectural-reconstruction` 10 技能、`unrender`、`blueprint`、`img2threejs`、`threejs-game-skills` 10 技能、`blender-53-skills` 28 技能、`real2sim-3dgs` 5 技能、`threejs-deterministic-pack` 24 技能、`mengto-3d-architecture` 13 技能、`image-blaster-world` 8 技能）
- **开箱即用三维漫游启动工程**：[`starter-kits/`](starter-kits/README.md)（含官方 [`stanford-campus-toolkit/`](starter-kits/stanford-campus-toolkit/README.md) 与影片无缝切漫游样板）
- **79 条三维与古建原始 Prompt 档案**：[`prompts/upstream-astra-prompts/`](prompts/upstream-astra-prompts/README.md)（含 [圆明园 1860 复原](prompts/upstream-astra-prompts/old-summer-palace-1860-restoration.md)、[华中科技大学](prompts/upstream-astra-prompts/huazhong-university-campus.md)、[雪后故宫](prompts/upstream-astra-prompts/forbidden-city-after-snow.md)、[雪后长城](prompts/upstream-astra-prompts/great-wall-after-snow-drone.md)、[方壶胜境漫游](prompts/upstream-astra-prompts/fanghu-shengjing-palace-walkthrough.md) 等）

对于未在根目录声明开源许可证的外部技能（如《圆明三园·画中行》的 `blender-architectural-restoration`），仍可通过同步工具一键拉取至本地 `vendor/` 目录：

```bash
# 查看注册表或按需拉取未静态打包的外部技能至本地 vendor/
python3 tools/sync_upstream_skills.py --list
python3 tools/sync_upstream_skills.py --fetch blender-architectural-restoration --target vendor/skills
```

---

## 七大内置通用 3D 重建 Skills 矩阵

每个 Skill 均包含标准 `SKILL.md`、`agents/openai.yaml`、领域参考规范（`references/`）以及可直接运行的脚本或样板代码：

| 阶段 | Skill 目录 | 核心职责 | 随附可执行工具 / 样板 |
|---|---|---|---|
| **Stage 1** | [`skills/spatial-gis-ingestion`](skills/spatial-gis-ingestion/SKILL.md) | 从 OSM Overpass、ArcGIS FeatureServer（实测支持庞贝 1,164 栋建筑图层）与 DEM 提取统一米制坐标、**保留内院天井孔洞（`holes`）与门洞（`portals`）** | [`fetch_arcgis_footprints.py`](skills/spatial-gis-ingestion/scripts/fetch_arcgis_footprints.py) · [`fetch_osm_site.py`](skills/spatial-gis-ingestion/scripts/fetch_osm_site.py) · [`render_layout_svg.py`](skills/spatial-gis-ingestion/scripts/render_layout_svg.py) |
| **Stage 2** | [`skills/evidence-architectural-reasoning`](skills/evidence-architectural-reasoning/SKILL.md) | 建模前对史料、考古图纸与实拍图做四级证据标注（`CONFIRMED / INFERRED / CONJECTURAL / UNKNOWN`）、防时代穿帮核查与结构模块拆解 | [`validate_evidence_plan.py`](skills/evidence-architectural-reasoning/scripts/validate_evidence_plan.py) · [`reconstruction_plan.schema.json`](skills/evidence-architectural-reasoning/schemas/reconstruction_plan.schema.json) |
| **Stage 3** | [`skills/blender-district-massing`](skills/blender-district-massing/SKILL.md) | 低 Token（省 85%–90%）大规模建筑群 Blender 建模：6 大标准集合、含内院镂空的白模体块、四时天光预设与自动化几何 QA | [`build_site_massing.py`](skills/blender-district-massing/scripts/build_site_massing.py) · [`inspect_blend_qa.py`](skills/blender-district-massing/scripts/inspect_blend_qa.py) |
| **Stage 4** | [`skills/parallel-landmark-refinement`](skills/parallel-landmark-refinement/SKILL.md) | 调度 4–9 个子 Agent 单文件无冲突并行精修核心地标，或从单张照片/平面图逆向纯代码模型；同机位快照迭代与面数/Draw Call 预算门禁 | [`dispatch_landmarks.py`](skills/parallel-landmark-refinement/scripts/dispatch_landmarks.py) · [`generate_ab_wipe_html.py`](skills/parallel-landmark-refinement/scripts/generate_ab_wipe_html.py) |
| **Stage 5** | [`skills/heritage-restoration-cinematics`](skills/heritage-restoration-cinematics/SKILL.md) | 中西方古典建筑比例模数（古罗马柱式砖石 & 宋清大木园林）、PBR 连续空间风化、废墟时间倒流镜头与对抗式盲测子 Agent 审片 | [`eastern-and-classical-moduli.md`](skills/heritage-restoration-cinematics/references/eastern-and-classical-moduli.md) · [`validate_shotlist.py`](skills/heritage-restoration-cinematics/scripts/validate_shotlist.py) |
| **Stage 6** | [`skills/cinematic-to-freeroam-webgl`](skills/cinematic-to-freeroam-webgl/SKILL.md) | **从复原影片无缝接管 Three.js 开放世界漫游**（入画行游 / 回到影片）、古今遗址同机位实时切换、200m 街区合批着色器与门洞内院碰撞体 | [`freeroam-handoff-starter/`](skills/cinematic-to-freeroam-webgl/assets/freeroam-handoff-starter/index.html)（零构建可运行样板） |
| **Stage 7** | [`skills/real2sim-3dgs-pbr`](skills/real2sim-3dgs-pbr/SKILL.md) | 考古摄影测量、LiDAR 点云与 3D Gaussian Splatting（`.ply/.splat`）配准至米制坐标，分解为去阴影可打光 PBR 网格与碰撞代理 | [`scan-to-editable-pipeline.md`](skills/real2sim-3dgs-pbr/references/scan-to-editable-pipeline.md) |

![二维米制蓝图与内院孔洞核验样例](examples/roman-insula-sample/verify_layout.svg)

---

## 仓库目录结构

```text
3D-rebuild/
├── skills/                          # 7 大通用 3D 重建主干 Agent Skills（Stage 1 -> Stage 7 统一管线）
├── upstream-skills/                 # 已静态拉取入库的 12 套上游开源技能包（共 104 个 SKILL.md，均保留原 LICENSE）
├── starter-kits/                    # 斯坦福官方 campus-toolkit 与影片无缝接管漫游启动工程
├── catalog/
│   ├── skills-registry.json         # 内置 + 上游开源 3D/Blender/Three.js/3DGS Skills 注册表
│   └── projects-matrix.json         # 校园复刻、圆明园/古建复原、CAD 数字孪生与案例库结构化索引
├── docs/
│   ├── workflow-architecture.md     # 端到端七阶段双轨（Blender 4K + WebGL 60fps）架构设计
│   ├── case-studies-campus.md       # 斯坦福、大工、南大鼓楼/仙林、北大、沈建大、华科技术拆解与官网包逐字节校验
│   ├── case-studies-heritage.md     # 《圆明三园·画中行》、YunyueLi 入画行游、卡兹克 4K、圆明园重生技术拆解
│   ├── datasets-and-gis-sources.md  # 全球开放 GIS/DEM/LiDAR 数据源与庞贝 PBMP 1,164 栋建筑实测字段字典
│   └── pompeii-79-blueprint.md      # 实战蓝图：《庞贝公元 79 年：从时间倒流影片直接走进开放世界古城》
├── prompts/                         # 4 套工程级通用模板 + upstream-astra-prompts/（79 条原始 3D 提示词档案）
├── examples/roman-insula-sample/    # 含内院天井与门洞的古罗马街坊测试夹具（site_layout / plan / shotlist）
├── tools/
│   ├── sync_upstream_skills.py      # 技能安装与外部上游包同步 CLI
│   └── validate_repo.py             # 全仓 111 个 SKILL 规范、许可证、JSON、Python 语法与链接自检工具
└── THIRD_PARTY_NOTICES.md           # 上游项目、Skills 与地理/考古数据许可证核查清单
```

---

## 上游生态全景导航

### 一、标杆级开源工程与技术拆解（详见 [`docs/`](docs/workflow-architecture.md)）

- **校园与城市复刻**（详见 [`docs/case-studies-campus.md`](docs/case-studies-campus.md)）：
  - **Matthew Yu · 斯坦福大学**：[在线试玩](https://stanfordsimulator.com/) · [技术复盘](https://matthewyu.dev/work/stanford-simulator) · [世界地图与 Skills](https://stanfordsimulator.com/world/)（X 200 万+ 浏览，首周 56.6 万访问，9 个并行 Agent，1,124 栋建筑；已逐字节确认官网压缩包与 GitHub 版 `SKILL.md` 完全一致且工具包采用 MIT 许可）
  - **卑微小宏 · 大连理工大学**：[DUT-Modeling](https://github.com/ruihong1109-ctrl/DUT-Modeling) · [Blender 工程下载](https://github.com/ruihong1109-ctrl/DUT-Modeling/releases) · [24 小时制作过程](https://www.bilibili.com/video/BV15pCQzhEzy/) · [成片《凌工路二号》](https://www.bilibili.com/video/BV1xoCUz6E51/)
  - **南京大学鼓楼校区 & 仙林校区**：[wang-jiahao/gulou](https://github.com/wang-jiahao/gulou)（[在线试玩](https://wang-jiahao.github.io/gulou/) · [建模流程](https://github.com/wang-jiahao/gulou/blob/main/docs/building-process.md)）· [super-xinz/nju-xianlin-campus-3d](https://github.com/super-xinz/nju-xianlin-campus-3d)
  - **更多高校与城市开源工程**：[北京大学 PKU-3D](https://github.com/sldyns/PKU-3D) · [沈阳建筑大学 SJZU-Modeling](https://github.com/mutianwei521/SJZU-Modeling) · [Stanford in Blender](https://github.com/minsik-ai/stanford-in-blender) · [华中科技大学完整提示词](https://github.com/JackChen-me/awesome-gpt-6.3-astra-blender/blob/main/prompts/huazhong-university-campus.md) · [Los Angeles in Code](https://github.com/tomdmeredith/los-angeles-in-code)
- **历史建筑与圆明园数字复原**（详见 [`docs/case-studies-heritage.md`](docs/case-studies-heritage.md)）：
  - **《圆明三园·画中行》**：[在线七分钟成片](https://yuanyang749.github.io/yuanmingyuan/) · [完整仓库](https://github.com/yuanyang749/yuanmingyuan) · [4K 渲染脚本](https://github.com/yuanyang749/yuanmingyuan/blob/main/render-4k.sh) · [建筑复原 Skill V2.0](https://github.com/yuanyang749/yuanmingyuan/blob/main/skills/blender-architectural-restoration/SKILL.md)
  - **圆明三园 · 入画行游**：[YunyueLi/Yuanmingyuan](https://github.com/YunyueLi/Yuanmingyuan) · [从影片第 21.25 秒直接走入自由漫游](https://yuanmingyuan.ungetsu.net/gallery.html?t=21.25#premiere)
  - **数字生命卡兹克 · 圆明园 1860 原生 4K**：[X 原视频](https://x.com/Khazix0918/status/2132275712455540912) · [公众号复盘](https://mp.weixin.qq.com/s/SfWJWb4JotCmONPz5g2N3g) · [完整 Prompt](https://github.com/JackChen-me/awesome-gpt-6.3-astra-blender/blob/main/prompts/old-summer-palace-1860-restoration.md) · [案例存档](https://carpentry-liu.github.io/awesome-astra-3d/cases/khazix-yuanmingyuan/)
  - **古今对照与程序化渲染**：[DegeninBtc/yuanmingyuan-reborn](https://github.com/DegeninBtc/yuanmingyuan-reborn) · [linxMeng23/yuanmingyuan-reconstruction](https://github.com/linxMeng23/yuanmingyuan-reconstruction) · [《桃花源记》实时多风格漫游](https://github.com/JimLiu/taohuayuan)
- **综合三维 AI 案例与提示词总库**：
  - [carpentry-liu/awesome-astra-3d](https://github.com/carpentry-liu/awesome-astra-3d)（800+ 条可追溯三维工程、源码筛选与建筑漫游专题）
  - [JackChen-me/awesome-gpt-6.3-astra-blender](https://github.com/JackChen-me/awesome-gpt-6.3-astra-blender)（CC0 原始提示词收录库）

### 二、精选上游开源 3D Skills 速查表

| 上游 Skill / 工具 | 仓库地址 | 核心用途 | 许可证 |
|---|---|---|---|
| `blender-architectural-restoration` | [yuanyang749/yuanmingyuan](https://github.com/yuanyang749/yuanmingyuan/blob/main/skills/blender-architectural-restoration/SKILL.md) | 历史建筑复原、PBR 材质、水面植物、运镜与滑动对比 | 未声明（见原作者仓） |
| `blender-campus-3d` | [mmc-cube/blender-campus-3d](https://github.com/mmc-cube/blender-campus-3d/blob/main/skills/blender-campus-3d/SKILL.md) | 2D 蓝图门禁、模块化白模精修与四天气一键切换 | MIT |
| `campus-simulator` & `campus-landmarks` | [stanfordsimulator.com](https://stanfordsimulator.com/world/) · [uncwsimulator](https://github.com/austinhttps/uncwsimulator) | OSM+DEM 1:1 浏览器世界构建 & 多子 Agent 并行地标精修 | MIT |
| `architectural-reasoning` (10 Skills) | [Ren-ally123/ai-architectural-reconstruction-skill](https://github.com/Ren-ally123/ai-architectural-reconstruction-skill) | 证据分级（CONFIRMED/INFERRED/UNKNOWN）与参数化验证 | MIT |
| `unrender` | [chingswy/unrender](https://github.com/chingswy/unrender/blob/main/SKILL.md) | 单图或多图分 6 阶段逆向为纯代码 Blender Cycles 场景 | MIT |
| `blueprint` | [Nyxera0x/blueprint](https://github.com/Nyxera0x/blueprint/blob/main/SKILL.md) | 2D 户型平面图 / 钢笔草图转逐构件 Blender 建筑与生长影片 | MIT |
| `img2threejs` | [img2threejs/img2threejs](https://github.com/img2threejs/img2threejs/blob/main/SKILL.md) | 单张参考图转质量门禁程序化 Three.js 模型或清洗 GLB | Apache-2.0 |
| `threejs-game-skills` (10 Skills) | [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | 第三人称操控、跟随相机、物理选型、AAA 着色器与性能剖析 | MIT |
| `blender-skills` (28 Skills) | [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | Blender 5.3 硬表面、Geometry Nodes、3DGS、烘焙与导出 QA | MIT |
| `gs-to-pbr-decompose` | [Roboparty/gpt-6-astra-real2sim-workflow](https://github.com/Roboparty/gpt-6-astra-real2sim-workflow) | 3D Gaussian Splatting 分解为水密 PBR 网格与 CoACD 碰撞体 | MIT |
| `blender-mcp` | [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) | LLM 与运行中 Blender 实例双向实时视口截图与交互控制 | GPL-3.0 |

---

## 本地体验与自检验证

```bash
# 1. 从古罗马街坊样例生成 2D 矢量核验底图、校验史料证据方案与分镜表
python3 skills/spatial-gis-ingestion/scripts/render_layout_svg.py \
  --input examples/roman-insula-sample/site_layout.json \
  --out examples/roman-insula-sample/verify_layout.svg

python3 skills/evidence-architectural-reasoning/scripts/validate_evidence_plan.py \
  --plan examples/roman-insula-sample/reconstruction_plan.json

python3 skills/heritage-restoration-cinematics/scripts/validate_shotlist.py \
  --shotlist examples/roman-insula-sample/shotlist.json

# 2. 启动「时间倒流影片 -> 无缝接管 Three.js 开放世界漫游」零构建样板
python3 -m http.server 8420 --directory skills/cinematic-to-freeroam-webgl/assets/freeroam-handoff-starter

# 3. 运行全仓规范、JSON、Python 语法与链接完整性检查
python3 tools/validate_repo.py
```

---

## 许可证与合规声明

本仓库原创的 Skills、脚本、Schema、样板代码与技术文档采用 [MIT License](LICENSE)。所有索引或通过同步脚本拉取的上游仓库、提示词及地理/考古测绘数据（如 OpenStreetMap、庞贝 PBMP ArcGIS 图层）均保留其原作者权利与对应数据许可条款，详见 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。
