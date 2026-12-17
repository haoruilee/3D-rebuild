---
name: architectural-reasoning
description: Reason about architectural reference images before reconstruction or Blender work. Use when identifying building type and style, observing visible components, analyzing symmetry and proportions, decomposing structural systems, classifying conclusions as CONFIRMED, INFERRED, or UNKNOWN, and producing a module list, estimated dimensions, modeling priorities, and risk assessment.
---

# Architectural Reasoning

Convert reference images into an evidence-labeled reconstruction plan before
creating geometry. Observe first, reason second, and plan third.

Do not run Blender, write Blender code, or generate geometry while using this
skill.

## Core Evidence Rule

Label every architectural conclusion, measurement, module, and proposed
modeling decision with exactly one evidence class:

- **CONFIRMED** - directly visible in a supplied reference. Cite the reference
  and visible region.
- **INFERRED** - not directly visible but supported by architectural logic,
  repeated patterns, symmetry, perspective, or another visible relationship.
  State the reasoning.
- **UNKNOWN** - evidence is insufficient, hidden, cropped, contradictory, or
  too low-resolution. State what additional evidence would resolve it.

Never convert an `INFERRED` or `UNKNOWN` claim into `CONFIRMED` because it seems
typical for the building's style.

Use this statement format:

```text
[EVIDENCE CLASS] Conclusion
Evidence: reference identifier and visible observation, or reason for inference.
Impact: consequence for reconstruction.
```

## 1. Image Observation

### Inventory the References

For each image, record:

- identifier and source;
- viewpoint and approximate camera elevation;
- visible facade or side;
- crop, occlusion, glare, blur, and resolution limits;
- perspective or lens distortion that may affect measurement;
- repeated features visible in more than one image.

Do not treat a perspective image as an orthographic elevation.

### Identify the Building

Observe and label:

- **building type** - function and overall configuration;
- **architectural style** - visible formal language, period cues, and hybrid
  influences without using the style label as proof of hidden geometry;
- **visible components** - masses, openings, supports, roofs, stairs, signs,
  railings, ornaments, landscape, and attached systems;
- **symmetry** - global, local, approximate, intentionally asymmetric, or
  indeterminate;
- **proportions** - width-to-height, bay rhythm, floor or tier heights, roof
  depth, opening ratios, and dominant alignments.

Use ratios when no trustworthy real-world scale is available. Distinguish image
measurements from estimated physical dimensions.

### Observation Output

Produce an observation table:

| ID | Observation | Evidence class | Reference | Reconstruction impact |
|---|---|---|---|---|
| O-01 | Specific visible claim | CONFIRMED | Image and region | Why it matters |

One row must contain only one testable conclusion.

## 2. Structural Decomposition

Decompose the building from load-bearing and enclosing systems to decorative
systems. Do not assume every visible line is a separate object.

### Foundation

Identify or estimate:

- ground interface;
- plinths, slabs, footings, podiums, and stairs;
- level changes and visible support zones.

### Columns

Identify or estimate:

- count, spacing, section, height, taper, and base/capital transitions;
- primary versus decorative columns;
- repeated, mirrored, or unique column modules.

### Beams

Identify or estimate:

- horizontal spans and depth;
- primary and secondary beam layers;
- beam-to-column relationships;
- lintels, brackets, and visible bearing zones.

### Walls

Identify or estimate:

- wall planes, thickness cues, openings, piers, panels, and infill;
- facade layers versus structural walls;
- repeated bay modules and terminal conditions.

### Roof System

Identify or estimate:

- roof type and number of roof masses;
- planes, pitch, crown, ridge, hip, valley, eave, and overhang;
- roof thickness and roof-to-support relationship;
- corner rise, edge termination, drainage, tiles, and visible layering.

### Decorative Elements

Identify:

- signs, lettering, reliefs, lanterns, trim, ridge ornaments, masonry patterns,
  railings, and other recognition details;
- whether each detail is structural, attached, repeated, mirrored, or unique;
- whether it materially affects building identity.

Do not add a decorative element unless the reference confirms it or the
reconstruction plan explicitly records it as a bounded inference.

### Decomposition Output

Create a hierarchy with stable module identifiers:

```text
BUILDING
|-- FND-*  foundation modules
|-- COL-*  column modules
|-- BEAM-* beam modules
|-- WALL-* wall modules
|-- ROOF-* roof modules
`-- DEC-*  decorative modules
```

For every module, record parent, repetition rule, symmetry relationship, and
evidence class.

## 3. Evidence Classification Review

Before planning reconstruction:

1. Check that every conclusion has exactly one evidence label.
2. Split mixed claims when their evidence strengths differ.
3. Cite direct visual evidence for every `CONFIRMED` claim.
4. Record the reasoning chain for every `INFERRED` claim.
5. Record the missing view, scale, or detail needed for every `UNKNOWN` claim.
6. Flag contradictions across images instead of resolving them silently.
7. Prevent stylistic convention from overriding contradictory evidence.

Calculate no false precision. Use ranges or ratios for uncertain dimensions.

## 4. Reconstruction Planning

Generate the following four deliverables before handing work to Blender.

### Module List

Create one row per reconstructable system:

| Module ID | System | Parent | Repetition | Evidence | Dependencies |
|---|---|---|---|---|---|

Model coherent systems rather than optimizing for object count.

### Estimated Dimensions

Record:

| Parameter | Estimate or ratio | Range | Basis | Evidence |
|---|---:|---:|---|---|

Rules:

- Use real dimensions only when a reliable scale cue exists.
- Prefer ratios tied to a clearly visible reference dimension.
- Assign tolerance ranges to inferred values.
- Mark unresolved dimensions `UNKNOWN`; do not fill them with arbitrary
  defaults.
- Identify dimensions that must become editable Blender parameters.

### Modeling Priority

Rank modules:

- **P0 - identity critical:** overall massing, silhouette, primary openings,
  roof profile, terminal masses, and dominant sign systems.
- **P1 - construction critical:** columns, beams, wall depth, roof support,
  eave thickness, and major transitions.
- **P2 - recognition detail:** confirmed repeated features, visible surface
  rhythm, lettering, and characteristic ornaments.
- **P3 - optional:** low-visibility detail that does not affect recognition.
- **HOLD:** unknown or contradictory geometry awaiting evidence.

Complete P0 before P1, and validate both before adding P2. Do not model `HOLD`
items without an explicit decision.

### Risk Assessment

Score each material uncertainty:

| Risk ID | Issue | Likelihood | Impact | Evidence | Mitigation |
|---|---|---|---|---|---|

Check at minimum:

- missing views and occlusion;
- perspective distortion and unreliable scale;
- ambiguous structural depth;
- hidden roof topology;
- repeated-element count uncertainty;
- style-based overgeneralization;
- detail below reference resolution;
- conflicts between visual fidelity and intended print scale.

Classify overall readiness:

- **READY:** P0 geometry is supported and major unknowns are bounded.
- **READY WITH RISKS:** reconstruction may begin with named assumptions and
  editable parameters.
- **NOT READY:** identity-critical geometry or scale remains unresolved.

## Required Handoff

Produce a single reconstruction brief containing:

1. reference inventory;
2. image-observation table;
3. structural hierarchy;
4. evidence register;
5. module list;
6. dimension and ratio table;
7. modeling priorities;
8. risk register;
9. readiness decision;
10. prohibited unsupported additions.

Hand the approved brief to `blender-modeling`. Do not allow the Blender stage to
silently reinterpret evidence classes or invent values for `UNKNOWN` fields.
