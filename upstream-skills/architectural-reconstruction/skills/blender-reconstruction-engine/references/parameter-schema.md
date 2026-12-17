# Component Parameter Schema

## Contents

1. Schema Purpose
2. Required Component Record
3. Dimensions
4. Confidence Source
5. Material
6. Representation Type
7. Dependencies and Repetition
8. Editability and Locks
9. Validation Metadata
10. Schema Example

## 1. Schema Purpose

Use one uniform specification for every generated architectural component.
Keep project evidence, plan parameters, generation behavior, and validation
traceable.

Reject records that omit dimensions, confidence source, material, or
representation type.

## 2. Required Component Record

Each component specification must contain:

| Field | Requirement |
|---|---|
| `component_id` | Stable project-unique identifier |
| `module_id` | Source reconstruction-plan module |
| `generator` | Foundation, column, beam, facade, roof, ridge, or eave |
| `name` | Human-readable architectural name |
| `parent_id` | Owning component or building root |
| `coordinate_system` | Named origin, axes, units, and datum |
| `dimensions` | Required dimension record |
| `confidence_source` | Evidence and confidence record |
| `material` | Material role and evidence record |
| `representation_type` | Authorized representation |
| `dependencies` | Required components and anchors |
| `repetition` | Unique, array, mirrored, or explicit instances |
| `editability` | Editable parameters and locked values |
| `validation` | Tolerances, measurements, and required views |
| `status` | Ready, generated, held, failed, or validated |

## 3. Dimensions

Record every dimension as:

| Field | Requirement |
|---|---|
| `parameter_id` | Source plan parameter |
| `name` | Width, height, depth, rise, spacing, pitch, or other measure |
| `value` | Authorized nominal value |
| `unit` | Explicit unit or `ratio` |
| `minimum` | Allowed lower bound |
| `maximum` | Allowed upper bound |
| `estimate_status` | `MEASURED`, `ESTIMATED`, or `UNRESOLVED` |
| `lock_policy` | `LOCKED`, `TUNABLE`, or `HOLD` |
| `consumers` | Components that depend on the dimension |

Rules:

- Do not use a value without a unit.
- Do not generate from `UNRESOLVED` or `HOLD`.
- Keep inferred high-impact dimensions `TUNABLE`.
- Keep confirmed approved global dimensions `LOCKED`.
- Preserve ratios when absolute scale is unavailable.
- Record derived dimensions and their source equation.

## 4. Confidence Source

Record:

| Field | Requirement |
|---|---|
| `evidence_class` | `CONFIRMED`, `INFERRED`, or `UNKNOWN` |
| `confidence` | `HIGH`, `MEDIUM`, `LOW`, or `UNRESOLVED` |
| `reasoning_claim_ids` | Source reasoning statements |
| `plan_parameter_ids` | Source plan parameters |
| `reference_ids` | Image or evidence identifiers |
| `basis` | Measurement, ratio, symmetry, repetition, or bounded inference |
| `uncertainty` | Known ambiguity or distortion |
| `approval` | Approver or approved-plan version |

Rules:

- General architectural knowledge is not a project reference.
- A generator must not upgrade evidence or confidence.
- `UNKNOWN` plus `UNRESOLVED` produces `HOLD`.
- A bounded `INFERRED` value must preserve its range and rollback point.

## 5. Material

Record:

| Field | Requirement |
|---|---|
| `material_id` | Stable material identifier |
| `role` | Structural, envelope, finish, glazing, trim, or symbolic |
| `source` | Reference, approved inference, or neutral placeholder |
| `base_color` | Value or `UNRESOLVED` |
| `roughness` | Value, range, or `UNRESOLVED` |
| `metallic` | Value or range |
| `transmission` | Value or range |
| `normal_detail` | None or approved surface system |
| `scale` | Real or visual texture scale |
| `editable` | Whether later validation may tune the material |

Rules:

- Material cannot replace visible mass or depth.
- Use a neutral placeholder when exact appearance lacks evidence.
- Do not infer cultural color schemes from style alone.
- Keep print materials separate from visual materials.

## 6. Representation Type

Allow:

- `GEOMETRY`: generate physical form.
- `MATERIAL`: assign surface representation without architectural depth.
- `HYBRID`: generate main form and assign secondary material detail.
- `OMIT`: record an approved omission.
- `HOLD`: generate nothing until evidence or approval exists.

Record:

- decision rule;
- target view or scale;
- evidence;
- fallback behavior;
- validation requirement.

Do not silently switch representation to make generation easier.

## 7. Dependencies and Repetition

Dependencies must list:

- required parent component;
- required anchors;
- required dimensions;
- required stage gate;
- optional components;
- failure behavior.

Repetition must list:

- pattern type;
- count;
- spacing or explicit transforms;
- mirror plane when applicable;
- variant IDs;
- terminal-instance rules.

Do not generate repeated components as unrelated manual copies.

## 8. Editability and Locks

For each editable parameter, record:

- parameter ID;
- current value;
- allowed range;
- update consumers;
- regeneration scope;
- validation checks triggered by change.

For each locked value, record:

- lock source;
- approved version;
- dependent components;
- violation behavior.

A child component cannot override a locked parent dimension.

## 9. Validation Metadata

Require:

- expected bounds;
- measured bounds;
- expected count;
- generated count;
- position and spacing tolerances;
- interface and anchor checks;
- silhouette views;
- structural continuity checks;
- material assignment checks;
- representation checks;
- deviation and warning list;
- pass, fail, or held status.

## 10. Schema Example

Use this as a documentation example, not as generator code:

```yaml
component_id: "ROOF-CENTRAL-001"
module_id: "ROOF-001"
generator: "roof"
name: "central primary roof"
parent_id: "STR-CENTRAL-001"
coordinate_system: "BUILDING_LOCAL_MM"
dimensions:
  - parameter_id: "DIM-ROOF-SPAN-001"
    name: "span"
    value: 120.0
    unit: "mm"
    minimum: 116.0
    maximum: 124.0
    estimate_status: "ESTIMATED"
    lock_policy: "TUNABLE"
confidence_source:
  evidence_class: "INFERRED"
  confidence: "MEDIUM"
  reasoning_claim_ids: ["O-ROOF-003"]
  plan_parameter_ids: ["DIM-ROOF-SPAN-001"]
  reference_ids: ["REF-FRONT-01", "REF-LEFT-01"]
material:
  material_id: "MAT-ROOF-NEUTRAL"
  role: "envelope"
  source: "neutral placeholder"
representation_type: "GEOMETRY"
dependencies: ["STR-CENTRAL-001"]
repetition:
  pattern: "unique"
editability:
  editable: ["DIM-ROOF-SPAN-001"]
  locked: []
validation:
  required_views: ["front", "left45", "right45"]
  status: "pending"
status: "ready"
```

Example values are illustrative only. Never copy them into a project.

