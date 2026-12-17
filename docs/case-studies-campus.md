# 热门 3D 校园与城市复刻案例深度技术拆解

校园复刻与古城复原在底层空间工程上完全同构：**两者都是「1,000+ 栋普通建筑体块 + 10 栋左右高辨识度核心地标 + 真实路网地形 + 昼夜天气与人物漫游」**。以下是近期最具代表性的开源校园三维重建项目横向对比与可迁移技术资产。

---

## 一、核心标杆案例对比矩阵

| 项目 | 技术栈 | 规模与传播实绩 | 开源内容与许可证 | 最值得复用的核心机制 |
|---|---|---|---|---|
| **Matthew Yu · 斯坦福大学**<br>[在线试玩](https://stanfordsimulator.com/) · [作者复盘](https://matthewyu.dev/work/stanford-simulator) · [X 原帖](https://x.com/matthewyuart/status/2127181770022150152) | Three.js + OSM + LiDAR + 9 个并行 Claude Code Agent | X 首发超 **200 万浏览**，首周 **56.6 万访问**；构建 **1,124 栋建筑**；带动全球 **50+ 所大学**跟进 | 官方发布 [Simulator Skill](https://stanfordsimulator.com/skill/campus-simulator.zip)、[Landmarks Skill](https://stanfordsimulator.com/skill/campus-landmarks.zip)、[Starter Toolkit](https://stanfordsimulator.com/skill/campus-toolkit.zip)（**MIT**） | ① 普通建筑 `250m` 分块合批 + **单共享立面着色器**（零单楼贴图）；<br>② 8–9 个子 Agent 并行搜平视照片精修地标（限 `20k tris` / `3 draw calls`）；<br>③ 剔除片元着色器 `sin()` 哈希改用 `texelFetch` 噪声图稳住 60 FPS。 |
| **卑微小宏 · 大连理工大学**<br>[GitHub](https://github.com/ruihong1109-ctrl/DUT-Modeling) · [Blender 工程](https://github.com/ruihong1109-ctrl/DUT-Modeling/releases) · [制作过程](https://www.bilibili.com/video/BV15pCQzhEzy/) · [成片](https://www.bilibili.com/video/BV1xoCUz6E51/) | GPT-6.3 Astra + Codex 持续模式 + Blender 4.5.9 LTS + C++/Metal | 24 小时从零构建 **907 MB** `.blend`、**2,252 万网格面**、**20,476 物件**、35 镜头 3 分钟成片 | 306 个构建与审计源码（**代码 MIT / 原创资产 CC BY 4.0**）+ 完整 `.blend` Release | ① OSM 主西双区 + AWS Terrarium `z13` 高程瓦片 + **55 篇校园新闻网 HTML 自动提取建筑层数与建成年份**；<br>② 自研 `spatial.cpp` 几何间距/射线支撑检查与 `skylight.cpp` 程序化天空 HDR（零网图贴墙）。 |
| **南京大学鼓楼校区**<br>[GitHub](https://github.com/wang-jiahao/gulou) · [在线试玩](https://wang-jiahao.github.io/gulou/) · [建模流程](https://github.com/wang-jiahao/gulou/blob/main/docs/building-process.md) | Three.js + Rapier 物理 + Meshopt 压缩 | 支持步行、骑行、高空滑翔及昼夜晴雨实时切换 | 完整源码与详尽工程复盘文档（**代码 MIT**） | ① **复杂占地保留内院孔洞与门廊架空裁切**，杜绝“画了一扇门，后面还是实心墙”；<br>② **视觉网格与 Rapier 碰撞体分离设计**，确保门洞、台阶、斜坡与玩家真实可通行空间严密一致。 |
| **流形涌现 · 华中科技大学**<br>[B 站原视频](https://www.bilibili.com/video/BV1jLCSztEXY/) · [完整提示词](https://github.com/JackChen-me/awesome-gpt-6.3-astra-blender/blob/main/prompts/huazhong-university-campus.md) | GPT-6.3 Astra + Blender Cycles | 24 FPS / 60 秒 / 2K Cycles 电影级预告片 | 完整原始中文 Prompt（索引库 **CC0-1.0**） | 长时无人值守持续模式（Continuous Mode）目标设定范式：明确帧率、时长、分辨率、室内外生活气息与不达照片级不停止的自主预算。 |

---

## 二、扩展发现的优质开源校园与城市工程

除上述四大案例外，通过检索最新开源索引（截至 2026-12），以下仓库同样公开了可直接研读的源码：

- **北京大学 `PKU-3D`（未名湖畔的燕园四季）**：[sldyns/PKU-3D](https://github.com/sldyns/PKU-3D) —— 古典中式校园建筑群（博雅塔、未名湖石舫、静园合院）与四季光影材质实时切换，对古建园林与现代漫游结合极有参考价值。
- **沈阳建筑大学 `SJZU-Modeling`**：[mutianwei521/SJZU-Modeling](https://github.com/mutianwei521/SJZU-Modeling) · [在线演示](https://mutianwei521.github.io/SJZU-Modeling/) · [B 站视频](https://www.bilibili.com/video/BV1gUmXzTE5y/) —— 稻田校园景观、四季植被状态机与长廊空间建模。
- **南京大学仙林校区 3D**：[super-xinz/nju-xianlin-campus-3d](https://github.com/super-xinz/nju-xianlin-campus-3d) —— Astra × Blender 大规模现代校区漫游与建筑摄影镜头组。
- **Stanford in Blender**：[minsik-ai/stanford-in-blender](https://github.com/minsik-ai/stanford-in-blender)（**MIT**）—— 纯 Python 生成的四组可编辑斯坦福标志性拱廊与院落 Blender 工程。
- **Blender 校园低 Token 标准化 Skill**：[mmc-cube/blender-campus-3d](https://github.com/mmc-cube/blender-campus-3d)（**MIT**）—— 提供 `verify_layout_overlay.py`、`build_massing.py`、`building_templates.py` 与 `render_weather_presets.py`（黄昏/晨光/雪景/灯火雨夜一键切换）。

---

## 三、斯坦福官网压缩包与 GitHub 社区镜像逐字节比对结论

针对斯坦福模拟器官网（`stanfordsimulator.com/skill/*.zip`）与 GitHub 社区仓库（[austinhttps/uncwsimulator](https://github.com/austinhttps/uncwsimulator)）的版本一致性，已完成逐字节校验：

1. `campus-simulator/SKILL.md`：官网包与 GitHub 版均为 **`13,078 bytes`，逐字节 100% 一致**；官网 `campus-simulator.zip` 完整包含 `references/{checklist.md, data-pipeline.md, landmarks.md, look.md, performance.md}` 共 6 个文件。
2. `campus-landmarks/SKILL.md`：官网包与 GitHub 版均为 **`7,748 bytes`，逐字节 100% 一致**。
3. `campus-toolkit.zip`：共 20 个文件（108 KB），根目录 `LICENSE` 明确声明为 **`MIT License (Copyright (c) 2026 Stanford Simulator contributors)`**，可通过本仓库 `python3 tools/sync_upstream_skills.py --fetch campus-toolkit` 一键拉取到本地 `vendor/` 目录研究。
