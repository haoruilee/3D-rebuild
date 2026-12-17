# 历史建筑与圆明园数字复原工程深度技术拆解

与现代校园相比，历史遗产复原多出两重挑战：**一是许多地上木构与屋顶已毁，必须把多源史料证据转化为可追溯的三维几何；二是观众渴望看到「从今日残垣断壁逆流回当年盛景，并亲自走入其中」的时空跨越感**。

---

## 一、五大圆明园与古建复原开源项目对比

| 项目 | 核心形态与规模 | 代码 / 资料入口 | 许可证核查 | 最值得迁移到古城复原的设计 |
|---|---|---|---|---|
| **《圆明三园·画中行》**<br>(`yuanyang749/yuanmingyuan`) | **7 分钟成片**、**71 章随片读图与史料索引**、**78 个镜头** | [在线观影](https://yuanyang749.github.io/yuanmingyuan/) · [GitHub 仓库](https://github.com/yuanyang749/yuanmingyuan) · [4K 脚本](https://github.com/yuanyang749/yuanmingyuan/blob/main/render-4k.sh) · [复原 Skill V2.0](https://github.com/yuanyang749/yuanmingyuan/blob/main/skills/blender-architectural-restoration/SKILL.md) | 未放置根目录 `LICENSE`（建议仅拉取学习，不直接复制分发源码） | ① 公开了含 **27 个脚本与参考文档**的 `blender-architectural-restoration` Skill（台明/木构/水面/花木/运镜/质量检查/滑动对比 `wipe.py`）；<br>② 严格区分「有据、类比、艺术推演」，禁止无说明混装异代构件；<br>③ 长片混合预算（区分原生 4K 实渲、底图合成与静帧推拉）。 |
| **圆明三园 · 入画行游**<br>(`YunyueLi/Yuanmingyuan`) | 15 镜 90 秒 Cycles 正片（2,160 帧）+ 70 张原生 4K 影像志 + **实时 WebGL2 三园漫游** | [第 21.25 秒入画行游入口](https://yuanmingyuan.ungetsu.net/gallery.html?t=21.25#premiere) · [GitHub 仓库](https://github.com/YunyueLi/Yuanmingyuan) | **GPL-3.0-or-later**（媒体与字库另见其 `NOTICE.md`） | **「从电影直接走进历史」的最佳工程范本**：<br>① `premiere15.json` 逐帧定位表将正片时间轴与 WebGL 空间坐标精确绑定；<br>② 观众在大宫门前暂停点 **「入画行游」** 即可步行/泛舟/飞行探索，点 **「回到影片」** 继续放映；70 张静帧图册同样可作为漫游出生点。 |
| **圆明园 1860 原生 4K**<br>（数字生命卡兹克） | 24 小时、消耗 30 亿 Token、参考 300+ 份史料，输出 **92.5 秒（2,220 帧）原生 4K** | [X 原视频](https://x.com/Khazix0918/status/2132275712455540912) · [制作复盘](https://mp.weixin.qq.com/s/SfWJWb4JotCmONPz5g2N3g) · [完整中文 Prompt](https://github.com/JackChen-me/awesome-gpt-6.3-astra-blender/blob/main/prompts/old-summer-palace-1860-restoration.md) · [案例存档](https://carpentry-liu.github.io/awesome-astra-3d/cases/khazix-yuanmingyuan/) | Prompt 收录库为 **CC0-1.0**（工程暂未进 `khazix-skills`） | ① **现状废墟 -> 时间回溯穿越**电影化开场；<br>② **对抗式多子 Agent 盲测审片**：“将不同视频片段交给独立子 Agent 判断是真实摄影还是计算机渲染并解释原因，不断迭代直到子 Agent 难以区分”。 |
| **圆明园 · 重生**<br>(`DegeninBtc/yuanmingyuan-reborn`) | 远瀛观与大水法实时 Three.js 遗址复原对比 | [GitHub 仓库](https://github.com/DegeninBtc/yuanmingyuan-reborn) | **MIT** | 同机位「废墟现状 vs 盛期复原」切换、时间轴演化与轻量化纯静态网页部署（`docs/` 直发 GitHub Pages）。 |
| **万园之园程序化复原**<br>(`linxMeng23/yuanmingyuan-reconstruction`) | 92.5 秒纯代码程序化短片 | [GitHub 仓库](https://github.com/linxMeng23/yuanmingyuan-reconstruction) | 未声明开源许可 | 19 个 Python 文件极简闭环（`dashuifa.py`、`haiyantang.py`、`landscape.py`、`shaders.py`、`score.py`、`verify.py`），展示如何用极少文件连模型、着色器与配乐一并程序化生成。 |

---

## 二、从这些项目中提炼出的三大黄金定律

1. **不要把历史鼎盛期做成“全城做旧废墟”**（来自 `yuanyang749`）：
   复原 1860 年焚毁前的圆明园或公元 79 年火山爆发前的庞贝时，那是一座**正在被日常使用、修缮和居住的鲜活城市**。材质真实感来自灰泥微凹凸、石阶踩踏磨边、屋檐水迹与墙根微苔，而不是给所有墙面叠满脏迹贴图。
2. **电影机位与实时 WebGL 机位必须同源生成**（来自 `YunyueLi`）：
   只要 Blender 建模与 WebGL 分区加载共享同一个局部米制原点（如 `YunyueLi` 以万方安和中宇为 `(0,0,0)`），导出 `premiere.json` 就能让预渲染高画质影片与实时可交互世界在任意帧无缝交接。
3. **证据链结构化 + 盲测视觉审片双轮驱动**（来自 `Ren-ally123` + `卡兹克`）：
   单靠自由 Prompt 容易犯史实穿帮；单靠结构规则容易显得像白模教学片。先用 `evidence-architectural-reasoning` 锁死史实边界，再用独立子 Agent 盲测挑出“CG 廉价感”修正光影和接触细节，是兼顾学术可信度与电影质感的最佳组合。
