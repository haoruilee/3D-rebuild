---
name: blender-modeling
description: Plan and implement procedural, parameter-controlled Blender architecture from an approved evidence specification. Use when defining reconstruction parameters, constructing modular building systems, generating repeated architectural assets, organizing derived master files, or producing matched-camera validation renders without inventing unsupported details.
---

# Blender Modeling

Translate an approved architectural analysis into an editable Blender master.
Treat dimensions, repeated systems, and camera views as controlled data.

## Preconditions

- Read the architecture-analysis handoff.
- Identify locked proportions, confirmed evidence, bounded inferences, and
  unresolved unknowns.
- Refuse to substitute generic architectural detail for missing evidence.

## Workflow

1. Define named parameters for global dimensions, module spacing, heights,
   depths, roof profiles, and repeated assets.
2. Build from large to small:
   - coordinate system and bounds;
   - primary masses and openings;
   - structural modules and load-path relationships;
   - roof and eave systems;
   - recognition details and repeated assets;
   - materials and presentation hierarchy.
3. Generate repeated elements from reusable functions or collections rather
   than independent manual copies.
4. Keep inferred dimensions isolated as parameters so later evidence can revise
   them safely.
5. Preserve approved source masters. Save each authorized phase as a new
   derived master with a clear phase identifier.
6. Maintain stable object naming, collection ownership, and camera identifiers.
7. Produce front and angled validation views using cameras agreed during
   analysis.

## Parameter Rules

- Separate global proportions from local detail parameters.
- Record units and coordinate conventions.
- Avoid destructive transforms when the procedural source can remain editable.
- Keep visual-detail geometry independent from print-only repair geometry.
- Prefer restrained reusable systems over uncontrolled object-count growth.

## Asset Generation Rules

- Generate assets only when visible or reasonably inferred from references.
- Preserve placement counts and rhythm as explicit parameters.
- Record whether an asset is unique, mirrored, repeated, or view-dependent.
- Do not add decorative assets merely to make the building look more elaborate.

## Output Contract

Produce:

- a parameter manifest;
- an editable Blender master or an implementation plan when execution is not
  authorized;
- a phase/change manifest;
- matched-camera validation renders;
- a list of deviations from the analysis handoff;
- a handoff package for `reconstruction-validation`.

Do not export manufacturing geometry unless printing work is separately
authorized.

