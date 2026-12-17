---
name: evidence-architectural-reasoning
description: 在编写任何 Blender 或 Three.js 几何代码前，对历史图纸、考古报告、老照片或现代实拍图进行证据分级（CONFIRMED / INFERRED / CONJECTURAL / UNKNOWN）、结构层级拆解与防穿帮复原规划。适用于历史遗址复原（如庞贝古城、圆明园）、地标古建逆向分析以及多源资料冲突裁决。
---

# 建筑史料与图像证据推理及复原规划（Stage 2）

历史建筑复原与高精度实景重建最大的质量事故，是把「同风格刻板印象」当成「该栋建筑的真实结构」，或把不同年代的构件无说明混装。本技能要求先观察、再分级、后规划，在本阶段**不运行 Blender，不生成网格**，只输出带证据标签的参数化复原契约 `reconstruction_plan.json`。

## 四级证据标签铁律

每一条空间尺度、结构部件与装饰结论必须且只能标记为以下四类之一：

| 标签 | 含义 | 必填依据与建模约束 |
|---|---|---|
| `CONFIRMED` | 在提供的实测图、考古轮廓、正射图或清晰照片中**直接可见** | 必须注明资料编号与可见部位（如 `REF-02 西立面柱廊第 1-6 开间`）；锁定几何比例 |
| `INFERRED` | 被遮挡或未拍全，但可由对称性、重复开间模数、阴影比例、结构承重逻辑严密推出 | 必须写明推理链与容差范围（如 `依据南侧 4 柱对称推演北侧回廊柱距 3.2±0.2m`） |
| `CONJECTURAL` | 本栋建筑缺失直接史料，参考**同一城市、同一时期、同一形制等级**考古/营造样本做出的受控艺术复原 | 必须写明类比参照物（如 `庞贝二层木构挑廊参照丰饶街 Casa del Menandro 同期复原图`），并将关键尺寸暴露为可调参数 |
| `UNKNOWN` | 证据不足、多源矛盾或完全损毁且无同期类比 | 标记为 `HOLD`，禁止下游建模 Agent 擅自脑补装饰；仅允许使用中性体块或留白 |

**防幻觉禁令**：当图片加载失败、被防盗链拦截或分辨率模糊不清时，**未读到的图绝不等于已观察**，严禁根据文件名猜测立面细节。

## 五步分析流程

### 1. 参考源清点与相机透视校正
- 建立 `references` 清单：记录每份图档/照片的年代、拍摄方位、仰俯角、镜头畸变与遮挡物。
- 严禁把广角透视照片直接当作正立面图量取宽高比；优先用已知基准尺度（如考古 CAD 平面门宽、标准砖缝、人物身高、台基实测边长）做比例锚点。

### 2. 防时代穿帮核查（Period & Chronology Gate）
- 明确设定复原目标时间切片 `target_epoch`（如 `Pompeii AD 79`、`Yuanmingyuan 1859`、`Campus 2026`）。
- 剔除晚于目标年代的改建或异地元素（例如：庞贝公元 79 年不可出现公元 2 世纪以后的帝国晚期砖拱样式；清代皇家园林不可混入现代铝合金窗框或错误朝代的斗栱踩数）。

### 3. 自下而上的结构系统拆解
不要把看到的每一条线都拆成碎物件，按承重与围护逻辑建立稳定模块树：
- `FND-*`：地形接口、台明/基座（Podium / Stylobate）、踏步、散水与排水沟；
- `COL-*`：柱础、柱身（收分/卷杀 Entasis）、柱头（Doric / Ionic / Corinthian 或斗栱柱头科）；
- `BEAM-*`：额枋/檐部（Architrave, Frieze, Cornice）、梁架、雀替、门楣；
- `WALL-*`：承重墙体（如庞贝 `opus incertum` / `opus reticulatum` 灰泥饰面）、开间墙垛、门洞凹口（保证真实墙厚，拒绝单层纸片墙）；
- `ROOF-*`：屋架坡度、内院四水归堂排水口（Compluvium -> Impluvium）或中式举折曲线、筒板瓦（Tegulae & Imbrices / 琉璃瓦当滴水）；
- `DEC-*`：壁画分期纹样、匾额题字、栏杆、檐铃、街头喷泉与店铺柜台（Thermopolium）。

### 4. 建模优先级（P0 -> P3 -> HOLD）
- **P0（身份轮廓级）**：总平面、建筑体量剪影、屋顶折线、主入口与柱廊节奏；
- **P1（结构景深级）**：门窗退进深度、挑檐出挑、柱廊阴影空间、台基高差（景深比贴图细节更能决定真实感）；
- **P2（识别特征级）**：标志性牌匾、山花浮雕、壁画色块分格、铺地拼花；
- **P3（氛围选配级）**：远景不可见的细小五金或室内深处陈设；
- **HOLD（证据挂起）**：存在史料冲突且影响外观身份的部位，列出需补充的证据清单。

### 5. 输出并校验复原契约

按 [`schemas/reconstruction_plan.schema.json`](schemas/reconstruction_plan.schema.json) 输出 `reconstruction_plan.json`，并运行自动校验：

```bash
python3 <skill_dir>/scripts/validate_evidence_plan.py --plan build/reconstruction_plan.json
```

校验通过（`readiness` 为 `READY` 或 `READY_WITH_BOUNDED_ASSUMPTIONS`）后，方可移交 `blender-district-massing`、`parallel-landmark-refinement` 或 `heritage-restoration-cinematics`。

## 参考资料

- 证据分级细则与跨时代穿帮检查清单：[`references/evidence-and-period-rules.md`](references/evidence-and-period-rules.md)
- 复原规划 JSON Schema：[`schemas/reconstruction_plan.schema.json`](schemas/reconstruction_plan.schema.json)
