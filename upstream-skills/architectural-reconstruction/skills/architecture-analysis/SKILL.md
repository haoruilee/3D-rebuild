---
name: architecture-analysis
description: Analyze architectural reference images before 3D reconstruction. Use when classifying a photographed building, decomposing it into structural and visual systems, distinguishing observed evidence from inference, scoring reference confidence, or preparing an approved reconstruction specification for Blender modeling.
---

# Architecture Analysis

Convert reference images into an evidence-controlled reconstruction
specification. Do not create geometry in this skill.

## Required Inputs

- Reference images with source labels.
- Known location, building identity, and intended output when available.
- Any locked dimensions, cameras, or previous approved decisions.

## Workflow

1. Inventory every reference and record viewpoint, crop, occlusion, resolution,
   and likely lens distortion.
2. Classify the building by function, construction logic, massing, and visible
   architectural language. Avoid using style labels as geometry instructions.
3. Establish primary proportions from the clearest reference before analyzing
   ornament or surface detail.
4. Decompose the building into reconstructable systems:
   - site and base;
   - primary masses and circulation openings;
   - columns, piers, walls, beams, and load paths;
   - roof planes, ridges, eaves, and corner systems;
   - signs, repeated assets, and recognition details;
   - materials and surface hierarchy.
5. Assign each claim one confidence class:
   - **confirmed**: directly visible in one or more references;
   - **inferred**: required by consistent geometry or architectural logic;
   - **unknown**: unsupported, hidden, or ambiguous.
6. Record contradictions between references instead of averaging them silently.
7. Define locked proportions, allowed approximation ranges, unresolved
   questions, and features that must not be invented.

## Output Contract

Produce:

- a building classification;
- a component hierarchy;
- a proportion and alignment table;
- an evidence map with reference identifiers;
- confidence labels for important decisions;
- reconstruction priorities ranked by recognition impact;
- explicit unknowns and prohibited generic additions;
- a handoff specification for `blender-modeling`.

Do not approve modeling when the primary silhouette, module count, or roof
topology remains unresolved.

