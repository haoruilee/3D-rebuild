# Prompt 01 · 大规模园区 / 校园 / 街区从 GIS 到 Blender 母版重建

将下方方括号 `[...]` 替换为你的目标地点后发送给挂载了本库 `skills/` 的 Agent：

```text
请使用 skills/spatial-gis-ingestion、skills/blender-district-massing 和 skills/parallel-landmark-refinement，在本地 Blender 中从零构建【目标名称，例如：XX大学主校区 / XX历史街区】的 1:1 米制可编辑三维场景。

严格按以下阶段推进，不得跳过门禁：

1. 空间底座与二维蓝图锁定：
   - 主动拉取目标区域的矢量建筑轮廓（OSM Overpass 或指定 ArcGIS 图层）、道路水系与高程数据，以【核心广场/主楼中心】为局部米制原点 (0, 0, 0) 生成 build/site_layout.json。
   - 完整保留合院与回字形建筑的内院孔洞（holes），剔除 4 m² 以下碎屑。
   - 选定 5-10 栋最具辨识度的建筑标记为 tier="hero"，其余归入参数化模板 tier="standard"。
   - 运行 render_layout_svg.py 输出 build/verify_layout.svg 并自检尺度、指北方向与路网连通性。

2. 白模体块与自动化拓扑审计：
   - 按 6 大标准 Collection 组织场景，生成地形路网与全区白模 build/Master_Massing.blend。
   - 运行 inspect_blend_qa.py 确保零悬空建筑、零缺失材质，并渲染正射顶视图 + 四向斜鸟瞰图与二维蓝图逐区核对。

3. 多 Agent 并行地标精修：
   - 对每栋 hero 地标分别搜集多方位地面平视实拍图（仅引述成功读取的真实图片，严禁直接把照片贴墙）。
   - 每栋 hero 地标独占 src/buildings/<id>.py（单文件 <= 250 行），挂载后移除原位置白模，线脚标牌外凸墙面 2-4 cm 防共面闪烁。
   - 用同机位渲染快照对比实拍照片，至少完成两轮“找前三大差异 -> 修正代码 -> 复查快照”闭环。

4. 四时天光与双轨交付：
   - 启用 AgX 色彩管理与物理天空，输出清晨晴空、金色黄昏、灯火雨夜三套 1920x1080 成品渲染图，并保存最终可编辑的 build/Master.blend 与 Draco 压缩的 build/world_draco.glb。
```

## 上游经典持续模式原案参考（华中科技大学案例）

> 来源：[流形涌现 · Bilibili BV1jLCSztEXY](https://www.bilibili.com/video/BV1jLCSztEXY/)，收录于 [JackChen-me/awesome-gpt-6.3-astra-blender](https://github.com/JackChen-me/awesome-gpt-6.3-astra-blender/blob/main/prompts/huazhong-university-campus.md)（CC0 索引，著作权归原作者）。

```text
我想让你创建、渲染并设计一个 Blender 场景，还原华中科技大学主校区。查找任何参考资料、文献、照片等……从其他照片级真实感场景中汲取灵感。目标是尽可能打造照片级真实感的场景，并为它录制一段预告片。无论从外部还是内部看，都要令人惊叹。选择一天中光线合适的时段，使用电影级光照。充分利用材质和光照。如果需要 NPC/人物，可以参考相关资料。研究你需要的任何视频和动画。让场景细节极其丰富，内部充满生活气息。无论是静态画面还是动态画面，都要看起来不错。在达到照片级真实感之前不要停下来。合理规划时间，你最终要交付的是一部 24 FPS、时长 60 秒的影片，使用 Blender Cycles 以 2K 分辨率渲染。
```
