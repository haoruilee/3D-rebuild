---
name: real2sim-3dgs-pbr
description: 将考古摄影测量（Photogrammetry）、实景激光扫描（LiDAR / Realsee）或 3D Gaussian Splatting（.ply / .splat）点云场景分解并重建为可编辑、可打光、带真实碰撞代理的 Blender / Three.js PBR 网格资产。
---

# 实景扫描与 3D Gaussian Splatting 转可编辑 PBR 资产（Stage 7）

许多文化遗产与建筑现场（例如庞贝丰饶街 13,000+ 测量点与 5,000+ 张测绘照片、无人机倾斜摄影、手持 LiDAR 或 3DGS `.ply` 扫描）拥有极佳的现存几何记录，但原始点云或高斯泼溅存在**无法随太阳角度改变阴影、无法将残垣向上补全复原、无物理碰撞体积且网页包体巨大**的局限。本技能指导 Agent 将扫描资产转化为语义分层的可编辑 PBR 网格。

## 三种实景转可编辑路线

| 输入资产类型 | 适用场景 | 推荐转换管线 |
|---|---|---|
| **多视角测绘照片 / COLMAP 稀疏点云** | 考古立面（壁画、浮雕石门、热食店柜台）、校园雕塑与校名石 | 提取正射立面展开图作尺度和纹样底板 -> 用程序化 `bpy` / Geometry Nodes 重建干净主结构 -> 仅对复杂雕像局部做烘焙高模降面（Normal + Albedo Bake） |
| **3D Gaussian Splatting (`.ply` / `.splat`)** | 已完成实景 3DGS 采集的街区或室内，需分离前景交互器物与背景 | 参考 `gs-to-pbr-decompose`：先自动校正重力轴（COLMAP `Y-down` -> Blender `Z-up`），按支撑平面分割前景物件，经高斯密度 Marching Cubes 提取水密网格、`xatlas` 自动展 UV 烘焙 `albedo/roughness`，并生成 CoACD 凹碰撞体 |
| **空间激光扫描 / 全景导出（如 Realsee / Matterport / E57）** | 室内展馆、古建内檐或地下遗迹 | 提取水平楼板切片与墙体轴线平面 -> 参数化生成正交/斜交可编辑墙板门窗（参考 `realsee-astra-blender` 与 `blender-roomkit`），摒弃破碎三角网背景 |

## 核心处理规范

1. **重力轴与米制真尺度标定**：
   - COLMAP 与部分 3DGS 工具默认输出无量纲尺度且为 `Y-down` 坐标系；导入 Blender 或 Three.js 前，必须利用至少 **2 组已知实测控制点间距**（如 GIS 建筑外墙长宽、标准轨距或门洞测绘宽度）求取刚体相似变换矩阵 $(s, \mathbf{R}, \mathbf{t})$，对齐到 Stage 1 的 `site_layout.json` 局部米制坐标系。
2. **去烘焙阴影（Delighting）后方可接入动态日影**：
   - 实景照片或 3DGS SH0 球谐颜色中自带拍摄当天的太阳硬阴影；若要放入支持“清晨 / 黄昏 / 火把夜景”切换的场景，必须对漫反射贴图做高通阴影均衡或用提取出的色板搭配程序化 Principled BSDF 替代原照片直贴。
3. **底面接地压平（Flat-Base Grounding）**：
   - 摄影测量与 3DGS 扫描永远缺失物体底面（器物底部与地面接触处呈破碎开口或鼓包），导出为独立资产前必须沿支撑平面截平封底并将轴心（Pivot）置于底面中心 `(0, 0, 0)`。
4. **高低模双层交付**：
   - 视觉层：重拓扑（Quad/Clean Triangulated）+ 法线贴图（WebGL 单件器物 `500 – 4,000 tris`，重点石雕 `<= 15,000 tris`）；
   - 碰撞层：简化凸包（Convex Hull）或 CoACD 多凸包组合，严禁把十万面扫描原始网格直接送入物理引擎。

## 参考资料

- 点云/3DGS 坐标配准、去光照烘焙与碰撞代理导出细则：[`references/scan-to-editable-pipeline.md`](references/scan-to-editable-pipeline.md)
