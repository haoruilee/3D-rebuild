# 3D 重建高密度提示词模板库（Prompts Library）

优秀的三维重建产出 = **结构化的工程约束（Skills） + 明确的交付标准与对抗式自检（Prompt）**。

本目录提炼了近期刷屏的圆明园 1860 原生 4K 复原、大连理工大学 24 小时全校区建模、华中科技大学预告片与斯坦福校园模拟器的提示词核心结构，提供 4 套可直接复制到 Claude Code、Codex（Continuous Mode）、Cursor 或 Antigravity 的通用模板：

| 模板文件 | 适用任务 | 联动核心 Skills |
|---|---|---|
| [`01-district-gis-to-blender.md`](01-district-gis-to-blender.md) | 整座大学校园、现代园区、城市街区从 GIS 到可编辑 Blender 母版 | `spatial-gis-ingestion` · `blender-district-massing` · `parallel-landmark-refinement` |
| [`02-heritage-4k-time-reversal.md`](02-heritage-4k-time-reversal.md) | 历史古建群/遗址（如庞贝、圆明园）史料考据、废墟时间回溯与 4K 电影级短片 | `evidence-architectural-reasoning` · `heritage-restoration-cinematics` |
| [`03-cinematic-to-freeroam-webgl.md`](03-cinematic-to-freeroam-webgl.md) | 从复原开场短片无缝切换到 60 FPS 浏览器开放世界自由漫游与古今对照 | `cinematic-to-freeroam-webgl` · `parallel-landmark-refinement` |
| [`04-photo-or-plan-to-procedural-3d.md`](04-photo-or-plan-to-procedural-3d.md) | 单张参考照片或 2D 户型平面图逆向生成纯代码可编辑 3D 模型 | `evidence-architectural-reasoning` · `parallel-landmark-refinement` |
| [`upstream-astra-prompts/`](upstream-astra-prompts/README.md) | 已静态拉取入库的 **79 条 GPT-6.3 Astra 原始 3D 提示词**（含 [圆明园 1860](upstream-astra-prompts/old-summer-palace-1860-restoration.md)、[华中科技大学](upstream-astra-prompts/huazhong-university-campus.md)、[雪后故宫](upstream-astra-prompts/forbidden-city-after-snow.md)、[雪后长城](upstream-astra-prompts/great-wall-after-snow-drone.md)、[爱丁堡老城](upstream-astra-prompts/edinburgh-old-town-cinematic.md) 等，CC0 索引） | 全阶段参考案例 |

## 提示词设计的三个关键杠杆

1. **禁止跳过二维蓝图直写三维网格**：在 Prompt 首段强制要求先产出并核对 `site_layout.json` 与 `verify_layout.svg`。
2. **明确量化终局交付指标**：写清目标帧率（如 `24 FPS` 或实时 `60 FPS`）、分辨率（`2K / 4K`）、时长（`60s / 90s`）、渲染器（`Blender Cycles + AgX` 或 `Three.js WebGL2`）及面数/Draw Call 预算。
3. **内置独立盲测审片子 Agent**：不要让写建模代码的同一个上下文自己夸自己“很逼真”；显式指示主 Agent 派生独立只读子 Agent 对单帧截图做“实拍 vs 廉价 CG”盲测挑刺，修完破绽再推进。
