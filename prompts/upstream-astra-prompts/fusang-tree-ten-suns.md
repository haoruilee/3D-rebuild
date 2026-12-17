# The Fusang Tree and the Ten Suns

By [Fini.Yang](https://x.com/FiniYang) · [View on X](https://x.com/FiniYang/status/2132044487329493245) · posted Dec 13, 2026

## Prompt

Copied word for word from [where the creator shared it](https://lab.finiyang.com/#fusang-ten-suns:astra). It belongs to Fini.Yang.

```text
# FUSANG & TEN SUNS // 山海经 · 东海汤谷万丈扶桑神树与十日凌空天穹巨构

Build a mythic, awe-inspiring Eastern cosmic-fantasy megastructure diorama of **The Fusang World Tree of Tanggu & The Ten Golden Suns (`山海经 · 东海汤谷万丈扶桑神树与十日凌空`)** in `Three.js` + `TypeScript` + `Vite` + `vite-plugin-singlefile`.

## 1. Mythic Bronze-Gold Cosmic Tree & Celestial Sun-Chariot Architecture
- **Boiling Whirlpool of the Eastern Sea (`东海汤谷巨型漩涡`)**: A vast custom GLSL swirling ocean maelstrom glowing with submerged geothermal golden-amber caustics, concentric boiling foam arcs, and billowing sea-mist clouds!
- **The Ten-Thousand-Zhang Fusang Sacred Tree (`万丈青铜发光扶桑神树`)**:
  - Monumental gnarled trunk sculpted from weathered ancient bronze-bark inlaid with **glowing incised oracle/constellation veins (`发光青铜星纹`)**, arching roots gripping jagged sea-crags above the whirlpool, and sweeping colossal tiered boughs crowned with shimmering gilded-crimson & jade-gold foliage clusters (`InstancedMesh` shimmering leaves).
  - **Ancient Celestial Armillary Rings & Cloud-Altar Bridges (`青铜浑天星环与悬空云桥`)**: Three massive slowly precessing engraved bronze celestial rings encircling the upper trunk, linked by delicate suspended stone stairways and floating cloud-altar pavilions!
- **The Ten Golden Suns & Three-Legged Crow Motifs (`九日栖枝 · 一日凌空`)**:
  - **Nine radiant solar orbs** perched harmoniously across the great boughs of the Fusang tree, each with custom GLSL coronal plasma turbulence and warm volumetric halo flares.
  - **The Tenth Sun (`巡天烈日`)** ascending majestically along a gleaming golden celestial ecliptic arc across the upper sky, trailing incandescent solar-feather plasma ribbons and igniting the surrounding cloud sea in molten gold!

## 2. Atmospheres, Cameras & Acoustics
- **3 Moods**: `Dawn of Tanggu` (deep teal-indigo sea whirlpool + blinding molten-gold suns — Default), `Solar Eclipse Solstice` (dramatic obsidian corona rings + crimson-gold bronze sheen), `Mythic Starry Tide` (luminous azure-gold bioluminescent ocean mist + serene glowing boughs).
- **4 Camera Presets**: `1 Hero Sea-to-Sky`, `2 Whirlpool Roots`, `3 Perched Suns Crown`, `4 Celestial Armillary Summit`.
- **WebAudio**: Deep oceanic whirlpool roar, resonant ancient bianzhong bronze chime chords, shimmering solar wind drone, and subtle bird-wing flame whoosh.

---

## Technical, Visual QA & Delivery Contract (REQUIRED)
- Work exclusively inside the current working directory (do NOT read parent or sibling directories). `node_modules` (`three`, `@types/three`, `typescript`, `vite`, `vite-plugin-singlefile`), `package.json`, `vite.config.ts`, and `tsconfig.json` are already provisioned — do NOT run `npm install`.
- Deliver a strictly offline single-file `dist-wall/index.html` (`npm run build:wall`) with **0 external network requests**, **0 external fonts/CDNs**, and **0 console errors/warnings**.
- Use `THREE.PCFShadowMap`, `ACESFilmicToneMapping`, procedural `Canvas2D` PBR maps (`Color`, `Normal`, `Roughness`, `Emissive` with max anisotropy), custom GLSL shaders where appropriate, and subtle restrained editorial HUD typography (**strictly ZERO generic neon-green hacker UI**).
- Include procedural WebAudio atmospheric soundscape unlocked on click/button (`RMS ~0.07–0.14`, `Peak <= 0.80`).
- Expose deterministic QA hooks on `window`:
  - `window.__setSceneState(opts)` (camera preset, mood/time-of-day, hero action/deformation state, pause/time)
  - `window.__advanceSimulation(dt)`
  - `window.__getSceneMetrics()` (`fps`, `triangles`, `drawCalls`, active preset/mood, hero state)
- Self-verify in real macOS headless Chrome (`/Applications/Google Chrome.app/Contents/MacOS/Google Chrome` with `--use-gl=angle --use-angle=metal`, `1440×810`) across **4–6 distinct camera presets & hero states**, stitch a clean labeled contact sheet `qa/overview.jpg` + `qa/report.json`, inspect `qa/overview.jpg` yourself, and polish any visual flaws, clipping, dark framing, or HUD overlap before finishing!
```

[Watch the video and copy the prompt on agentplugins.pro →](https://agentplugins.pro/ai-videos/gpt-6-3-astra/fusang-tree-ten-suns/?utm_source=github&utm_medium=readme&utm_campaign=awesome-gpt-6.3-astra-blender)

[All videos in this collection](../README.md)
