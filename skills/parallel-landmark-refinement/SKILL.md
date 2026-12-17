---
name: parallel-landmark-refinement
description: 调度多个子 Agent 并行精修 3D 场景中的核心地标建筑（Blender 或 Three.js），或根据单张照片/平面户型图逆向编写纯代码可编辑 3D 模型。涵盖无冲突单文件分配、实拍图同机位快照迭代、面数与 Draw Call 预算门禁及离线 A/B 滑动审片。
---

# 多 Agent 并行地标精修与图像逆向建模（Stage 4）

斯坦福校园模拟器（同时调度 9 个 Claude Code Agent）、Unrender、Blueprint 与 img2threejs 共同验证了一条高效范式：**主会话只做调度员与审片人（Dispatcher & Reviewer），每个子 Agent 独占一个构建文件，围绕「渲染快照 vs 真实照片」同机位闭环迭代**。

## 核心调度原则

1. **按代码边界分组，绝不按地理相邻硬凑**：
   - 每栋核心地标（`tier == "hero"`）独占一个构建文件（Blender：`src/buildings/<id>.py`；Three.js：`src/landmarks/<id>.js`）。
   - **禁止两个子 Agent 编辑同一个函数或全量覆写共享注册表**；主会话统一在最后更新 `landmarks/index.js` 或 `assemble.py`。
   - 同时并发的建模子 Agent 建议控制在 **4–9 个**，避免本地无头渲染抢占全部 GPU 导致测速失真。
2. **先找平视实拍图/考古图，绝不只看卫星俯视图**：
   - 卫星图与 LiDAR 只能定平面与檐高；立面材质、栏杆虚实、拱券分段、题字牌匾必须依据地面平视照片或立面测绘图（例如钢格栅栈桥在卫星图里极易被误判为实心混凝土桥墩）。
   - **读图诚实铁律**：请求图片返回 `403/429` 或空字节时，严禁凭想象描述画面或列入“已核对来源”。
3. **移除底层挤出白模，杜绝重叠闪烁**：
   - 手写精修地标挂载后，必须按 `building_id` 隐藏或剔除 `04_District_Buildings` 中同位置的挤出体块；贴墙线脚、匾额、窗框须外凸墙面 `2–4 cm`。
4. **单照片 / 户型图纯代码逆向（Unrender / Blueprint 路线）**：
   - 当输入为单张参考照或 2D 户型平面图时，严格按 `S0 构件树拆解 -> S1 相机焦距与透视地平线标定 -> S2 主体块与景深结构 -> S3 PBR 材质与主辅光 -> S4 同机位叠图修正前三大差异` 分阶段推进，严禁一次性盲写千行网格代码而不看中间渲染图。

## 性能与几何预算表

| 交付目标 | 单栋地标三角面预算 | Draw Calls / 材质槽上限 | 造型取舍准则 |
|---|---|---|---|
| **WebGL / Three.js 开放世界** | `<= 20,000 tris` | `<= 3 draw calls`（合并同材质网格） | 优先做 `20–60 m` 视距可读的**体积进深**（柱廊、拱券、挑檐、门洞退进）；拱券 `8–12` 段、圆柱 `8–16` 边；细碎雕花改用程序着色或法线 |
| **Blender Cycles 4K 影视近景** | `80,000 – 400,000 tris`（共享实例化构件） | `<= 12 Principled BSDF` | 近景瓦当、柱头、台阶倒角用真实几何产生接触阴影；重复斗栱/瓦垄/柱列必须共享 `Mesh Data` 实例 |

## 标准工作流

### 1. 生成无冲突并行任务单

从冻结的 `site_layout.json` 自动提取全部 `hero` 地标并生成每个子 Agent 的专属简报：

```bash
python3 <skill_dir>/scripts/dispatch_landmarks.py \
  --layout build/site_layout.json \
  --target threejs \
  --out-dir build/landmark_briefs
```

（若目标为 Blender 母版，传 `--target blender`。）

### 2. 子 Agent 闭环自检（每栋建筑必跑）

1. 将虚拟相机架设在与参考照片一致的机位与仰角，保存 `before.png`；
2. 对照参考照片列出**最明显的 3 处差异**（体量宽高比、屋脊轮廓、门窗开间节奏、地面交接高程、主色调）；
3. 修改自身独占的构建脚本，重新渲染 `after.png`，测量帧耗时或面数增幅；
4. 子 Agent **只汇报证据与快照路径，不自行执行 `git commit`**。

### 3. 主会话离线 A/B 滑动审片与合入

使用附带脚本生成零依赖离线 HTML 滑动比对页，逐栋核验同机位还原度：

```bash
python3 <skill_dir>/scripts/generate_ab_wipe_html.py \
  --before refs/forum_temple_ref.jpg \
  --after build/renders/forum_temple_v2.png \
  --title "Temple of Jupiter — Matched Camera Check" \
  --out build/reviews/temple_wipe.html
```

不合格项原路发回对应子 Agent 迭代；全部地标合入后，关闭多余后台端口与浏览器标签页，在完整加载状态下执行全局最终巡检。

## 参考资料

- 子 Agent 完整派单简报模板与多进程端口/GPU 隔离守则：[`references/subagent-brief-and-budgets.md`](references/subagent-brief-and-budgets.md)
