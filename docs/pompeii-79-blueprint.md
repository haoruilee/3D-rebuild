# 实战蓝图：庞贝公元 79 年（Pompeii AD 79）——从时间倒流影片走进开放世界古城

> **核心叙事主张（Pitch Hook）**
> 当其他人用 AI 复原历史的时候，我们让观众直接走进历史。
> 当维苏威火山灰退去、断壁残垣向上生长回鲜活古罗马街市的镜头结束，观众直接接过缰绳，自己决定下一步推开哪一扇门。

本蓝图展示如何组合本仓库的 **7 大通用 3D 重建 Skills**，把现代校园模拟器的工程效率与圆明园 4K 历史复原的考据深度结合到庞贝项目中。

---

## 一、传播与可行性对标锚点（可直接用于 Pitch）

1. **交互漫游破圈验证（Stanford Simulator, Matthew Yu）**：
   - 最多同时调度 **9 个 Claude Code Agent**，基于 OSM + LiDAR 构建 **1,124 栋建筑**；
   - X 首发超 **200 万浏览**，上线首周 **56.6 万次独立访问**，引发全球 **50+ 所高校**自发复刻。
2. **庞贝的天然空间同构优势**：
   - 斯坦福模拟器有 **1,124 栋校园建筑**；庞贝 PBMP 考古 GIS 恰好拥有 **1,164 栋现成建筑矢量轮廓**（含内院孔洞、门牌号与 Eschebach 建筑功能分类）以及丰饶街 **13,000+ 测量点与 5,000+ 张照片**。
   - 这意味着无需盲猜古城平面，完全可以复用「1,150 栋参数化合批街坊 + 10–14 座多 Agent 并行精修地标」的成熟工业管线。
3. **24 小时单人团队 4K 影视级产出验证**：
   - 大连理工大学 `DUT-Modeling`（24 小时生成 2,252 万面可编辑 `.blend` 与 3 分钟成片）与数字生命卡兹克圆明园 1860（24 小时参考 300+ 史料输出 92.5 秒原生 4K 时间回溯短片）证明了高密度代码生成管线的交付确定性。
4. **影片 -> 自由漫游无缝接管验证（`YunyueLi/Yuanmingyuan`）**：
   - 已验证在影片第 `21.25` 秒大宫门机位一键切入 WebGL2 步行/泛舟漫游并随时切回正片的流畅体验。

---

## 二、分阶段落地执行路线

### Phase 1：空间底座锁定（调用 `spatial-gis-ingestion`）
1. 以庞贝市政广场（Forum, `lon=14.4848, lat=40.7494`）为米制原点 `(0, 0, 0)`，拉取 PBMP `PBMP_NavMap2_BLD` 全部 1,164 栋建筑轮廓；
2. 叠加 Copernicus / Tinitaly DEM 生成古城向南微倾的熔岩台地高程，以及维苏威火山（公元 79 年喷发前的单峰锥体轮廓，注意喷发前山顶尚未炸出今日的双峰破火山口！）远景地形；
3. 自动保留所有 Domus 的前厅（Atrium）与柱廊花园（Peristyle）内院孔洞，输出 `pompeii_verify.svg` 完成平面门禁。

### Phase 2：首期切片选区与史料证据分级（调用 `evidence-architectural-reasoning`）
首期垂直切片（Vertical Slice）建议锁定 **「市政广场（Forum） -> 丰饶街西段（Via dell'Abbondanza） -> 悲剧诗人之家 / 法恩之家（House of the Faun）」** 黄金T字轴线，将 12 座建筑标为 `tier: "hero"`：
- 市政核心：朱庇特神庙（Temple of Jupiter）、阿波罗神庙、巴西利卡（Basilica）、食品市场（Macellum）、欧玛琪亚楼（Building of Eumachia）；
- 街市与民生：斯塔比奥浴场（Stabian Baths）、丰饶街阿赛利娜热食店（Thermopolium of Asellina，带真实大理石嵌瓮柜台与选举涂鸦）、面包房（Bakery with Lava Millstones）、大剧场与角斗士营房。
- 对每座地标输出 `reconstruction_plan.json`，剔除现代保护棚，区分石基实测（`CONFIRMED`）与二层木挑廊推演（`CONJECTURAL`）。

### Phase 3 & 4：全城街坊白模 + 多 Agent 并行精修地标（调用 `blender-district-massing` & `parallel-landmark-refinement`）
- **1,150+ 栋普通街坊（`standard`）**：按 `FUNCTION_ESCHEBACH` 归为 6 类罗马街坊原型（内院住宅 Domus、临街商铺 Taberna、工坊、花园院墙、小型神龛、城墙塔楼），用红陶筒板瓦（Tegulae & Imbrices）和庞贝三段式灰泥色板批量生成；
- **12 座核心地标（`hero`）**：运行 `dispatch_landmarks.py` 生成 12 份无冲突构建简报，并行启动 6–8 个子 Agent 各自编写独立构建模块并对照考古复原图与遗址实拍图同机位滑动审片（`generate_ab_wipe_html.py`）。

### Phase 5 & 6：90 秒时间倒流短片无缝切入 WebGL 开放世界（调用 `heritage-restoration-cinematics` & `cinematic-to-freeroam-webgl`）
1. **前 60–90 秒（电影叙事态）**：
   - 镜头掠过今日寂静的庞贝残垣与铺石车辙 -> 三维球面时间波纹扫过广场，坍塌的科林斯石柱归位、朱砂红壁画重现光泽、亚麻遮阳篷（Velarium）在晨风中展开、热食店升起炊烟；
2. **接管时刻（Handoff Moment）**：
   - 镜头最终落在市政广场通往丰饶街的拱门前（眼高 `1.70 m`），UI 浮现 **「接过缰绳 · 走进公元 79 年」**；
   - 观众按下 `W` 键的瞬间，零加载黑屏直接走过玄武岩跳石、推门拐进一座带蓄水池（Impluvium）的前厅内院，并可随时拖动底部时间轴在 **「今日考古遗址 <-> 公元 79 年鲜活古城」** 之间同机位切换对照。
