---
name: reconstruction-planning
description: Convert an approved architectural reasoning brief into an executable reconstruction plan before Blender implementation. Use when organizing foundation, structure, roof, and decorative modules; defining dimensions, estimates, ranges, and confidence levels; ordering modeling work from silhouette through decoration; identifying missing references, uncertain geometry, and forbidden assumptions; or preparing a plan document for Blender modeling agents.
---

# Reconstruction Planning

Transform evidence-labeled architectural reasoning into a deterministic work
plan that a Blender modeling agent can consume.

Do not inspect new reference images, write Blender code, run Blender, create
geometry, or silently revise the reasoning brief.

## Required Input

Require an approved architectural-reasoning brief containing:

- reference inventory;
- observation and evidence register;
- structural hierarchy;
- preliminary module list;
- dimension or ratio estimates;
- priority and risk findings;
- readiness decision;
- prohibited unsupported additions.

Stop and return the brief for correction when an identity-critical claim lacks
an evidence class or when the reasoning readiness is `NOT READY`.

## Evidence and Confidence

Preserve the input evidence labels:

- `CONFIRMED`: directly visible.
- `INFERRED`: supported architectural estimate.
- `UNKNOWN`: insufficient evidence.

Assign a separate implementation confidence level to every planned parameter:

- `HIGH`: supported by a reliable view, scale cue, or repeated measurement.
- `MEDIUM`: supported by consistent ratios, symmetry, or architectural logic.
- `LOW`: provisional and sensitive to missing or distorted evidence.
- `UNRESOLVED`: no executable value; hold the dependent task.

Evidence class describes the source of a claim. Confidence describes how safely
the plan can turn that claim into a parameter. Do not treat them as synonyms.

## 1. Module Decomposition

Convert the building hierarchy into four top-level systems. Give every module a
stable identifier, parent, dependencies, repetition rule, evidence class, and
acceptance test.

### Foundation

Use the prefix `FND-`.

Plan:

- ground plane and datum;
- footprint and base outline;
- plinths, podiums, slabs, stairs, and level changes;
- support contact zones and site interfaces.

Foundation modules establish origin, scale, footprint, and vertical datum for
all dependent systems.

### Structure

Use the prefix `STR-`.

Plan:

- primary masses and openings;
- columns, piers, posts, and spacing grids;
- beams, lintels, brackets, and load-path layers;
- walls, panels, infill, and structural depth;
- repeated bays, mirrored modules, and terminal conditions.

Separate repeated structural modules from unique transition modules.

### Roof System

Use the prefix `ROOF-`.

Plan:

- roof masses and plane topology;
- pitch, crown, ridges, hips, valleys, and corner transitions;
- eave projection, roof thickness, edge layers, and support relationships;
- terminal conditions, tile rhythm, and roof-specific recognition features.

Represent uncertain hidden roof topology as parameter alternatives or held
tasks, not invented final geometry.

### Decorative System

Use the prefix `DEC-`.

Plan:

- lettering, signs, reliefs, lanterns, trim, and visible ornaments;
- masonry or panel rhythms that are not structural modules;
- repeated, mirrored, unique, and attached assets;
- placement anchors on approved foundation, structure, or roof modules.

Decoration must depend on an approved host module and must not change locked
building proportions.

### Module Record

Use this schema:

| Field | Requirement |
|---|---|
| Module ID | Stable `FND-*`, `STR-*`, `ROOF-*`, or `DEC-*` identifier |
| Name | Specific architectural name |
| Parent | Owning module or `BUILDING` |
| Dependencies | Modules that must exist first |
| Repetition | Count, spacing, mirror, array, or unique rule |
| Evidence | `CONFIRMED`, `INFERRED`, or `UNKNOWN` |
| Confidence | `HIGH`, `MEDIUM`, `LOW`, or `UNRESOLVED` |
| Parameters | Referenced parameter identifiers |
| Deliverable | Observable modeling result |
| Acceptance | Measurable completion test |

Do not optimize the plan for object count. Plan coherent architectural systems.

## 2. Parameter Planning

Create a parameter register before defining modeling tasks.

### Parameter Categories

Define:

- global dimensions and coordinate conventions;
- overall width, depth, and height;
- footprint, datum, and module grid;
- bay spacing and repeated counts;
- column, beam, wall, and opening dimensions;
- roof span, pitch, rise, crown, thickness, and eave projection;
- decorative size, depth, spacing, and attachment offsets;
- camera-independent ratios needed for validation.

### Parameter Record

Use this schema:

| Field | Requirement |
|---|---|
| Parameter ID | Stable identifier such as `DIM-WIDTH-001` |
| Name | Human-readable architectural dimension |
| Value | Planned value or ratio |
| Unit | Explicit unit or `ratio` |
| Range | Allowed minimum and maximum |
| Estimate status | `MEASURED`, `ESTIMATED`, or `UNRESOLVED` |
| Evidence | `CONFIRMED`, `INFERRED`, or `UNKNOWN` |
| Confidence | `HIGH`, `MEDIUM`, `LOW`, or `UNRESOLVED` |
| Basis | Reference, ratio, symmetry, or dependency used |
| Lock policy | `LOCKED`, `TUNABLE`, or `HOLD` |
| Consumers | Module and task identifiers using the parameter |

### Parameter Rules

- Use physical dimensions only when a scale basis exists.
- Use ratios when scale is unavailable.
- Store estimated values with ranges; avoid false precision.
- Mark every `UNKNOWN` value as `UNRESOLVED` and `HOLD` unless an explicit,
  bounded placeholder is approved.
- Make high-impact inferred values `TUNABLE`.
- Make confirmed global proportions `LOCKED` after approval.
- Never let a decorative parameter control silhouette or structural dimensions.

## 3. Modeling Order

Plan tasks in this mandatory order.

### Stage 1: Silhouette

Plan:

- footprint and overall bounds;
- primary masses and openings;
- global height and width relationships;
- dominant roof outline and terminal masses.

Gate: approve matched-view silhouette and proportions before Stage 2.

### Stage 2: Structure

Plan:

- column and pier grids;
- beams, walls, bays, openings, and support depth;
- roof support hierarchy;
- repeated structural systems and terminal transitions.

Gate: approve module rhythm, structural continuity, and locked bounds before
Stage 3.

### Stage 3: Architectural Joints

Plan:

- column bases and capitals;
- beam-column bearing relationships;
- wall-beam and corridor-pavilion transitions;
- roof-to-eave, ridge, hip, corner, and edge terminations;
- shadow gaps and visible construction layers.

Gate: approve construction hierarchy and transition logic before Stage 4.

### Stage 4: Surface Details

Plan:

- roof tile direction and controlled rhythm;
- masonry, panel, and facade segmentation;
- signboard faces, borders, and relief fields;
- visible material boundaries.

Gate: confirm that surface work supports rather than obscures architectural
form.

### Stage 5: Decoration

Plan:

- confirmed lettering and signs;
- lanterns, ornaments, trim, end caps, and other recognition assets;
- repeated placement and attachment rules.

Gate: verify reference support, count, scale, and host attachment for every
decorative module.

Do not schedule a later-stage task to compensate for an unapproved earlier
stage.

## Task Specification

Give each task:

| Field | Requirement |
|---|---|
| Task ID | Stable stage-prefixed identifier |
| Stage | `1` through `5` |
| Objective | One observable outcome |
| Inputs | Approved modules, parameters, and references |
| Dependencies | Completed task identifiers |
| Allowed changes | Explicit scope |
| Forbidden changes | Locked systems and assumptions |
| Procedure | Tool-independent modeling intent |
| Validation | View, metric, or geometry check |
| Stop condition | Evidence or dependency problem that halts work |
| Output | Named model state, render, or report expected later |

Keep tasks small enough to validate independently. Split large work into
analysis, implementation, and validation steps when the Blender stage begins.

## 4. Risk Management

Create a risk register before declaring the plan executable.

### Missing References

Identify:

- absent rear, side, roof, detail, or scale views;
- occluded structural connections;
- cropped terminal elements;
- low-resolution recognition features.

Define the affected modules and whether work can proceed with tunable parameters
or must remain on hold.

### Uncertain Geometry

Identify:

- ambiguous depth and hidden topology;
- uncertain counts, spacing, pitch, curvature, or thickness;
- contradictions between views;
- features that may be surface treatment rather than geometry.

For each uncertainty, define a range, alternate interpretation, validation view,
and rollback point.

### Forbidden Assumptions

List assumptions that modeling agents must not make, including:

- adding generic style decoration;
- assuming perfect symmetry without evidence;
- inventing hidden structural layers;
- copying dimensions from an unrelated building;
- converting low-resolution texture into dense geometry;
- resolving `UNKNOWN` parameters with arbitrary defaults;
- altering locked proportions to fit decorative assets;
- treating a print-repaired mesh as the editable architectural master.

### Risk Record

| Risk ID | Type | Affected items | Likelihood | Impact | Mitigation | Gate |
|---|---|---|---|---|---|---|

Use `BLOCKING`, `CONTROLLED`, or `ACCEPTED LIMITATION` for the gate decision.
Any blocking identity or silhouette risk prevents Blender implementation.

## Output: Reconstruction Plan Document

Produce one self-contained Markdown document with this exact section order:

1. `Plan Metadata`
2. `Input Reasoning Brief`
3. `Scope and Locked Decisions`
4. `Coordinate and Unit Convention`
5. `Module Hierarchy`
6. `Module Register`
7. `Parameter Register`
8. `Modeling Stages`
9. `Executable Task List`
10. `Validation Gates`
11. `Risk Register`
12. `Forbidden Assumptions`
13. `Held Unknowns`
14. `Required Deliverables`
15. `Readiness Decision`

Include document version, input version, target building, intended model use,
and change policy in `Plan Metadata`.

Set the readiness decision to:

- `EXECUTABLE` when all blocking dependencies are resolved;
- `EXECUTABLE WITH CONTROLLED RISKS` when remaining uncertainties have bounded
  parameters and validation gates;
- `BLOCKED` when silhouette, primary structure, scale, or another
  identity-critical dependency is unresolved.

## Blender Agent Handoff Contract

Require a downstream Blender modeling agent to:

1. read the entire reconstruction plan before implementation;
2. use only listed modules and parameters;
3. honor task order, dependencies, locks, and forbidden assumptions;
4. stop when a blocking risk or held parameter is encountered;
5. record deviations instead of changing the plan silently;
6. preserve approved masters and create derived phases;
7. return the named validation deliverables after each gate.

The plan describes executable modeling intent, not Blender code. End this skill
after producing and validating the plan document.

