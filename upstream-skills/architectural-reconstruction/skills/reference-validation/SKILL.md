---
name: reference-validation
description: Independently evaluate whether architectural reconstruction renders match their reference images. Use when comparing silhouette, proportions, structure, architectural joints, and surface details; classifying differences as A matching, B acceptable approximation, or C major mismatch; scoring silhouette, structural, and detail fidelity; calculating overall validation confidence; or detecting blocking proportion, geometry, component, and unsupported-assumption issues before printing.
---

# Reference Validation

Evaluate whether a reconstruction represents the same physical building shown
in the references. Judge reference fidelity, not render attractiveness.

Do not write Blender code, run Blender, generate geometry, repair the model, or
accept the modeling agent's conclusions without independent review.

## Independence Rules

Keep validation independent from the modeling agent:

1. Use a separate validation run or agent.
2. Read the approved reasoning brief and reconstruction plan as requirements.
3. Inspect reference images, matched renders, camera metadata, and declared
   model outputs directly.
4. Do not read the modeling agent's self-assessment, proposed score, or defense
   before completing the first-pass findings and scores.
5. Do not modify the model or instruct tools to hide a discrepancy.
6. Cite visible evidence for every difference classification.
7. Record uncertainty rather than resolving it in favor of the model.

The validator may read implementation manifests after first-pass scoring only
to check parameter locks, deviations, and provenance.

## Required Inputs

Require:

- original architectural reference images with stable identifiers;
- approved architectural-reasoning brief;
- approved reconstruction plan and its tolerance ranges;
- renders from the reconstruction;
- camera identifier, projection, focal length, crop, resolution, and view
  orientation for every render;
- declared model phase or version.

Prefer at least:

- one primary facade view;
- one left or right oblique view;
- one view showing important roof or depth relationships;
- close-ups only for identity-critical joints or details.

If a required comparison view is missing, lower confidence and record a missing
reference or render issue. Do not infer a pass from an attractive unmatched
view.

## Preflight: Match the Views

Before judging geometry:

1. Pair each render with the closest reference view.
2. Normalize crop, orientation, and visible ground plane where practical.
3. Compare camera elevation, vanishing direction, perspective strength, and
   focal-length effect.
4. Separate camera mismatch from model mismatch.
5. Mark any pair `NOT COMPARABLE` when camera differences prevent a reliable
   judgment.

Do not score a dimension from a `NOT COMPARABLE` pair. Request a corrected
render or use another supported view.

## 1. Image-to-Render Comparison

Review each dimension independently. Record reference ID, render ID, visible
evidence, difference class, severity, and affected modules.

### Silhouette

Compare:

- overall width, height, depth impression, and mass distribution;
- roof outline, crown, ridges, eaves, corners, and terminal masses;
- major openings, voids, projections, and ground contact;
- global symmetry or confirmed asymmetry;
- identity-critical contours at thumbnail scale.

Test silhouette before considering materials or decoration.

### Proportions

Compare:

- width-to-height and depth-to-width relationships;
- bay counts and spacing rhythm;
- central-to-wing and body-to-roof ratios;
- opening, column, beam, wall, and roof proportions;
- repeated-element count, interval, and scale;
- alignments and vertical or horizontal datums.

Use approved ratios and tolerance ranges from the reconstruction plan. Avoid
false precision when the reference has strong perspective distortion.

### Structure

Compare:

- foundation and base organization;
- primary masses, openings, walls, and terminal conditions;
- column and pier placement;
- beam layers, spans, and visible support relationships;
- roof support hierarchy and structural depth;
- repeated modules, transitions, and load-path logic visible in the reference.

Do not approve generic architectural plausibility when the visible structure
differs from the photographed building.

### Architectural Joints

Compare:

- column bases, capitals, and beam bearings;
- beam-column, wall-beam, and pavilion-corridor transitions;
- roof-to-eave depth;
- ridge, hip, valley, corner, and roof-edge termination;
- layered construction, attachment, overlap, and visible shadow gaps.

Classify a joint only when its scale and view make it observable.

### Surface Details

Compare:

- roof tile direction and rhythm;
- masonry, panel, and facade segmentation;
- signboards, lettering, relief depth, and borders;
- material boundaries that describe form;
- confirmed decorative assets, placement, count, and orientation.

Do not penalize absent detail below the reference resolution unless the
reconstruction plan identifies it as required.

## 2. Difference Classification

Classify every observed difference:

### A: Matching

Use `A` when:

- the render agrees with visible reference evidence;
- proportions remain within approved tolerance;
- the correct component, relationship, and architectural identity are present;
- any residual pixel difference is caused by lighting, material, background, or
  minor camera variation rather than geometry.

### B: Acceptable Approximation

Use `B` when:

- exact evidence is incomplete but the result remains inside an approved
  inferred range;
- the approximation preserves silhouette, structural logic, and identity;
- the difference is not identity-critical;
- the plan explicitly permits the simplification or controlled risk;
- the approximation does not introduce unsupported architectural language.

State the limitation and the evidence gap that justifies approximation.

### C: Major Mismatch

Use `C` when:

- an identity-critical silhouette or proportion is visibly wrong;
- structural topology, module count, placement, or roof relationship conflicts
  with confirmed evidence;
- a confirmed component is missing, duplicated, or attached incorrectly;
- a visible architectural joint has the wrong construction logic;
- unsupported geometry or generic decoration changes the building's identity;
- a difference exceeds the approved tolerance without documented evidence.

One blocking `C` issue prevents validation approval regardless of average score.

## Difference Register

Use this schema:

| Field | Requirement |
|---|---|
| Difference ID | Stable `DIF-*` identifier |
| Dimension | Silhouette, proportion, structure, joint, or surface detail |
| Reference | Reference ID and visible region |
| Render | Render ID and visible region |
| Observation | One testable difference |
| Class | `A`, `B`, or `C` |
| Severity | `MINOR`, `MATERIAL`, or `BLOCKING` |
| Evidence | `CONFIRMED`, `INFERRED`, or `UNKNOWN` |
| Affected items | Module, parameter, or task identifiers |
| Required action | Accept, document, rerender, replan, or revise |

Do not combine unrelated differences into one row.

## 3. Evidence-Based Scoring

Use a 0 to 100 scale. Score only observable, comparable evidence.

### Silhouette Score

Evaluate:

- overall contour and massing;
- primary proportions;
- roof and terminal outlines;
- major openings and negative space.

Weight identity-critical views more than close-ups.

### Structural Score

Evaluate:

- foundation, mass, column, beam, wall, and roof organization;
- module count, spacing, hierarchy, and transitions;
- architectural joints and visible support logic.

### Detail Score

Evaluate:

- surface segmentation and roof rhythm;
- signs, lettering, relief, and material boundaries;
- confirmed decorative systems and repeated placement.

Do not allow dense decoration to compensate for silhouette or structural errors.

### Score Bands

- `90-100`: strong match with no material discrepancy;
- `75-89`: credible match with controlled B approximations;
- `60-74`: recognizable but materially inaccurate;
- `0-59`: major reconstruction failure or insufficient fidelity.

### Weighted Fidelity

Calculate:

```text
weighted fidelity =
  silhouette score * 0.45 +
  structural score * 0.40 +
  detail score * 0.15
```

Report the three component scores and weighted fidelity to one decimal place.
Do not report more precision than the evidence supports.

### Overall Confidence

Report confidence in the validation, separate from fidelity:

- `HIGH`: multiple comparable views cover silhouette, depth, structure, and
  required details with reliable camera matching.
- `MEDIUM`: primary facade and one supporting view are comparable, but some
  geometry or detail remains occluded or inferred.
- `LOW`: views are sparse, poorly matched, distorted, occluded, or insufficient
  for important claims.
- `INSUFFICIENT`: no reliable image-to-render comparison can support a score.

Explain the confidence using reference coverage, render coverage, camera match,
resolution, occlusion, and evidence quality.

If confidence is `INSUFFICIENT`, withhold final fidelity scores rather than
inventing them.

## 4. Blocking Issue Detection

Create a blocking issue whenever any of the following affects building identity
or an approved locked requirement.

### Wrong Proportions

Detect:

- incorrect overall width, height, depth, roof-to-body, or central-to-wing
  relationships;
- wrong bay spacing, module count, opening size, or terminal scale;
- deviations outside approved parameter tolerance.

### Wrong Geometry

Detect:

- incorrect roof type, profile, topology, crown, eave, or corner system;
- wrong structural hierarchy or connection;
- false symmetry, duplicated geometry, or incorrect transitions;
- geometry that visually contradicts confirmed evidence.

### Missing Components

Detect:

- absent confirmed foundation, structural, roof, sign, or decorative modules;
- missing repeated units;
- omitted identity-critical joints or terminations;
- incomplete lettering or recognition assets when required.

### Unsupported Assumptions

Detect:

- generic style decoration without evidence;
- invented hidden geometry presented as confirmed;
- arbitrary dimensions replacing held unknowns;
- copied features from unrelated architecture;
- unapproved changes to locked proportions or modules;
- print-driven distortion of the visual master.

## Blocking Issue Record

| Field | Requirement |
|---|---|
| Issue ID | Stable `BLK-*` identifier |
| Type | Proportion, geometry, missing component, or unsupported assumption |
| Evidence | Reference and plan requirement |
| Affected items | Module and parameter identifiers |
| Impact | How the issue changes identity or validity |
| Resolution owner | Reasoning, planning, modeling, or render production |
| Required evidence | View or measurement needed to close the issue |
| Status | `OPEN` or `RESOLVED` |

Do not prescribe geometry beyond what the evidence supports. Route evidence
problems to reasoning, plan problems to reconstruction planning, and
implementation discrepancies to the modeling agent.

## Validation Decision

Use:

- `PASS`: no blocking issue, weighted fidelity at least 90, and confidence is
  `HIGH` or `MEDIUM`.
- `CONDITIONAL PASS`: no blocking issue, weighted fidelity at least 75, and all
  B approximations are documented and approved.
- `REVISION REQUIRED`: any blocking C issue or weighted fidelity below 75.
- `INSUFFICIENT EVIDENCE`: confidence is `INSUFFICIENT` or required comparisons
  cannot be made.

Scores never override an open blocking issue.

## Required Output

Produce one independent validation report with this section order:

1. `Validation Metadata`
2. `Independence Declaration`
3. `Input Inventory`
4. `View Pairing and Camera Comparability`
5. `Silhouette and Proportion Findings`
6. `Structural Findings`
7. `Architectural Joint Findings`
8. `Surface Detail Findings`
9. `Difference Register`
10. `Blocking Issues`
11. `Scores`
12. `Overall Confidence`
13. `Validation Decision`
14. `Required Next Actions`

Include:

- silhouette score;
- structural score;
- detail score;
- weighted fidelity;
- overall confidence;
- open blocking issue count;
- final validation decision.

End after reporting. Do not modify the model, generate corrected geometry, or
perform printing preparation.

