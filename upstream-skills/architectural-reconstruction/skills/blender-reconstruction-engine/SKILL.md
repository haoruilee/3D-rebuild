---
name: blender-reconstruction-engine
description: Convert approved architectural reconstruction plans into engineering-oriented procedural Blender generation instructions. Use when specifying reusable generators for roofs, ridges, eaves, columns, beams, facades, and foundations; mapping dimensions, confidence sources, materials, and representation types into editable parameters; defining deterministic component dependencies and generation order; or requiring component manifests, parameter records, and validation metadata from a Blender modeling agent.
---

# Blender Reconstruction Engine

Define executable procedural modeling instructions for a Blender agent. Build
architectural systems from approved modules and parameters, not from generic
tutorial steps or uncontrolled manual mesh editing.

The repository now includes a minimal implementation in `engine/` for generic
columns, beams, roofs, and facades. It may be executed only with a validated,
authorized input specification; it must not be used to generate or score a
benchmark candidate until that benchmark's frozen input package and approved
plan are complete.

## Required Inputs

Require:

- an approved reconstruction plan with readiness `EXECUTABLE` or
  `EXECUTABLE WITH CONTROLLED RISKS`;
- module hierarchy and task dependencies;
- parameter register with values, ranges, evidence, confidence, and lock policy;
- representation decisions from the architectural knowledge base;
- material requirements;
- validation views, tolerances, and forbidden assumptions;
- output naming and phase policy.

Stop when a required module is `HOLD`, a blocking risk is open, or an input
parameter lacks an authorized value or bounded range.

## Reference Routing

- Read
  [references/component-generators.md](references/component-generators.md)
  to define roof, ridge, eave, column, beam, facade, and foundation generators.
- Read [references/parameter-schema.md](references/parameter-schema.md) to map
  plan parameters into a uniform component specification.
- Read [references/output-contract.md](references/output-contract.md) to define
  manifests, naming, validation metadata, phase outputs, and handoff records.

Read all three before authoring a complete engine execution specification.

## Engine Principles

1. Generate from named parameters and stable coordinate conventions.
2. Build reusable architectural systems rather than isolated mesh objects.
3. Keep confirmed locks immutable and inferred dimensions editable.
4. Make every generated component traceable to plan modules and evidence.
5. Execute dependency order: foundation, structure, roof, joints, surface, and
   decoration.
6. Separate visual-source geometry from print-only derivatives.
7. Produce validation metadata at every stage.
8. Fail explicitly when inputs are unresolved.

## Generator Lifecycle

For every component:

1. Validate the component specification against the parameter schema.
2. Resolve parent transforms, datums, dependencies, and host relationships.
3. Select the authorized representation type.
4. Construct primary dimensions and silhouette.
5. Construct structural depth and component interfaces.
6. Apply repetition, mirroring, arrays, or controlled variants.
7. Attach material identifiers without using material to hide missing geometry.
8. Register editable parameters and locks.
9. Emit component objects or collections under stable names.
10. Calculate bounds, counts, and validation measurements.
11. Record warnings, deviations, and held outputs.
12. Add the component to the manifest.

The lifecycle is an execution contract. It is not permission to create
unsupported detail.

## Generation Policy

Prefer:

- parametric construction;
- reusable component generators;
- parent-child module relationships;
- stable IDs and deterministic names;
- shared dimensions and datums;
- non-destructive, editable parameters;
- controlled arrays and mirrored systems;
- bounded variants for inferred geometry;
- incremental stage validation.

Avoid:

- manual vertex-by-vertex mesh editing as the primary method;
- untracked transform changes;
- duplicated one-off objects for repeated systems;
- applying transforms or modifiers destructively without a manifest reason;
- object-count growth without architectural ownership;
- hard-coded dimensions that bypass the plan;
- silent fallback values for unknown parameters;
- dense detail before silhouette and structure approval;
- geometry created only to imitate a style.

## Representation Control

Allow only:

- `GEOMETRY`: component requires physical form.
- `MATERIAL`: component is a shallow visual property only.
- `HYBRID`: major form is geometry and secondary detail is material.
- `OMIT`: approved omission at the target scale.
- `HOLD`: unresolved and not generated.

Do not let a generator change its representation type without a plan deviation
record and approval.

## Execution Stages

### Stage 1: Foundation and Datums

Establish world units, origin, ground plane, footprint, vertical datums, and
support contacts.

### Stage 2: Primary Structure

Generate masses, columns, beams, walls, openings, grids, repeated bays, and
terminal structural modules.

### Stage 3: Roof System

Generate roof masses, ridges, eaves, visible thickness, intersections, and
authorized roof transitions.

### Stage 4: Architectural Joints

Generate approved bases, capitals, bearings, roof-to-eave relationships, beam
ends, edge terminations, and transition modules.

### Stage 5: Facade and Surface Systems

Generate facade depth, panels, major recesses, projections, and authorized
surface representation.

### Stage 6: Decoration

Generate only confirmed or explicitly approved signs, lettering, trim, and
recognition assets after their host systems pass validation.

Do not advance when a stage gate fails.

## Required Engine Specification

Produce a document containing:

1. engine metadata and input versions;
2. coordinate and unit conventions;
3. generator registry;
4. component specifications using the parameter schema;
5. dependency graph and execution order;
6. editable and locked parameter map;
7. representation and material assignments;
8. stage gates and validation checks;
9. failure and rollback behavior;
10. required output manifests and metadata.

Implementations must preserve this specification and output contract. Any
project-specific Blender execution remains a separately authorized task.
