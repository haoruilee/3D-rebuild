---
name: reconstruction-validation
description: Validate an architectural Blender reconstruction against its reference images and approved evidence specification. Use when performing same-camera image comparison, silhouette and proportion review, architectural hierarchy checks, geometry-quality inspection, regression review, or issuing an acceptance and visual-gap report.
---

# Reconstruction Validation

Determine whether the model reads as the same physical building as the
references. Do not reward attractive rendering when geometry is inaccurate.

## Required Inputs

- Approved architecture-analysis specification.
- Current model phase and parameter manifest.
- Reference images and matched-camera renders.
- Previous accepted phase when regression review is required.

## Image Comparison

1. Match camera position, focal length, crop, and image framing before judging
   geometry.
2. Compare silhouette, width-height relationships, opening rhythm, roof
   profile, terminal masses, and recognition features.
3. Use overlays, edge comparisons, or difference views when available.
4. Separate camera mismatch, lighting mismatch, and geometry mismatch.
5. Rank gaps by their effect on building identity rather than by ease of repair.

## Geometry Review

Review:

- component alignment and symmetry where intended;
- roof-to-eave depth and corner transitions;
- structural continuity and visible support logic;
- intersections, coplanar surfaces, duplicates, and accidental gaps;
- modifier dependencies, transforms, normals, and naming consistency;
- preservation of locked dimensions, cameras, and approved systems.

Do not perform print-manifold repair unless the task has entered the printing
stage.

## Decision Classes

- **accepted**: identity, proportions, hierarchy, and required details satisfy
  the approved target.
- **accepted with documented limitations**: remaining gaps are caused by
  unresolved or unavailable evidence.
- **revision required**: a visible, supported discrepancy materially weakens
  fidelity.

## Output Contract

Produce:

- a same-camera comparison set;
- a visual gap report with evidence references;
- a geometry review;
- a regression and lock-preservation report;
- an acceptance decision;
- precise correction requests limited to supported evidence.

When revision is required, route the issue to the skill that owns it:
`architecture-analysis` for evidence decisions or `blender-modeling` for
implementation.

