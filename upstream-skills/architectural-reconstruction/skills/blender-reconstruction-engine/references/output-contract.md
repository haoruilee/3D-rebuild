# Engine Output Contract

## Contents

1. Output Package
2. Component Manifest
3. Parameter Manifest
4. Validation Metadata
5. Naming and Ownership
6. Phase and Regeneration Policy
7. Failure and Deviation Records
8. Validation Handoff

## 1. Output Package

When an authorized execution is run, require the procedural engine to produce:

- an editable Blender source master;
- a component manifest;
- a parameter manifest;
- material and representation assignments;
- generator execution metadata;
- validation metadata;
- matched-camera validation renders;
- warning, failure, and deviation records;
- a phase handoff document.

The minimal engine implementation currently emits the component manifest,
parameter manifest, generator metadata, and validation metadata. It does not
create cameras, renders, `.blend` deliverables, or any benchmark candidate by
default.

## 2. Component Manifest

Record one entry per generated, omitted, or held component:

| Field | Requirement |
|---|---|
| Component ID | Stable identifier |
| Module ID | Source plan module |
| Generator | Generator contract used |
| Object names | Blender objects or collections |
| Parent | Owning component |
| Dependencies | Resolved component IDs |
| Representation | Geometry, material, hybrid, omit, or hold |
| Material IDs | Assigned materials |
| Bounds | Local and world dimensions |
| Count | Generated instance count |
| Parameters | Consumed parameter IDs |
| Evidence | Confidence-source record |
| Status | Generated, validated, held, or failed |

The manifest must include non-generated `OMIT` and `HOLD` records so absence is
intentional and traceable.

## 3. Parameter Manifest

Record:

- plan parameter ID;
- engine parameter path;
- value, unit, minimum, and maximum;
- measured, estimated, or unresolved status;
- evidence class and confidence;
- locked, tunable, or held policy;
- dependent components;
- last change and source;
- regeneration scope;
- validation checks triggered.

No parameter may exist only inside an object's untracked transform.

## 4. Validation Metadata

### Global Metadata

Record:

- expected and measured building bounds;
- world units and origin;
- module and object counts;
- missing, extra, held, and failed component counts;
- locked-parameter violations;
- dependency and cycle checks;
- approved camera identifiers;
- validation render identifiers;
- plan, engine, and model versions.

### Component Metadata

Record:

- expected and measured dimensions;
- anchor and parent checks;
- repetition count and spacing;
- transform consistency;
- material assignment;
- representation compliance;
- silhouette and interface checks;
- warnings, deviations, and status.

### Stage Metadata

Record:

- input state;
- generators executed;
- components affected;
- parameters changed;
- gate checks;
- render or measurement evidence;
- pass, fail, or rollback decision.

## 5. Naming and Ownership

Use deterministic names:

```text
<SYSTEM>__<MODULE_ID>__<ROLE>__<INSTANCE>
```

Examples:

```text
ROOF__ROOF-001__PRIMARY__001
STR__STR-COL-001__COLUMN__004
FACADE__STR-WALL-002__PANEL__003
```

Rules:

- one component owns each generated object;
- repeated objects share a module and have unique instance IDs;
- helper geometry belongs to a named generator collection;
- validation cameras and render helpers use separate namespaces;
- print-only objects must not share ownership with the visual master.

## 6. Phase and Regeneration Policy

- Preserve approved source masters.
- Create derived phases for authorized changes.
- Regenerate the smallest affected component subtree after a tunable parameter
  change.
- Re-run every dependent validation check.
- Do not regenerate unrelated locked systems.
- Record generator version and input manifest hash.
- Keep rollback points at completed stage gates.

Deterministic regeneration means the same approved inputs and generator version
produce the same component structure and manifest, excluding explicitly
declared nondeterministic rendering effects.

## 7. Failure and Deviation Records

Record:

| Field | Requirement |
|---|---|
| Record ID | Stable failure or deviation ID |
| Component | Affected component |
| Stage | Execution stage |
| Type | Missing input, lock violation, dependency, generation, or validation |
| Expected | Plan requirement |
| Actual | Observed result |
| Evidence | Parameter, manifest, or render evidence |
| Action | Hold, rollback, replan, or request evidence |
| Owner | Reasoning, planning, engine, modeling, or validation |
| Status | Open or resolved |

Never silently clamp a parameter, delete a failed component, or substitute
generic geometry.

## 8. Validation Handoff

Provide the independent reference-validation agent with:

- original reference identifiers;
- approved reconstruction plan;
- component and parameter manifests;
- matched-camera renders;
- camera metadata;
- bounds and counts;
- open deviations and held components;
- engine and model version;
- a declaration that the modeling agent's self-score is excluded.

Do not include a proposed validation score. The independent validator assigns
scores and blocking issues.
