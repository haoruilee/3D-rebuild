# AI Architectural Reconstruction Skill

An evidence-led AI-assisted workflow for planning and validating controllable
Blender architectural reconstructions.

The repository includes a minimal, executable Blender engine for four generic
architectural components: columns, beams, roofs, and facades. It is a tested
foundation for future plan-specific generators, not a complete reconstruction
engine or a generated benchmark model.

## Goals

- Aim to reconstruct a specific physical building rather than a generic architectural style.
- Separate visible evidence from inference and unsupported invention.
- Preserve parameter control throughout procedural Blender modeling.
- Validate visual fidelity before preparing manufacturing geometry.
- Support collectible presentation as well as FDM and resin workflows.

## Workflow

`Image + Knowledge -> Reasoning -> Planning -> Module Decomposition -> Procedural Blender Engine -> Validation -> Printing`

```text
Image ---------------------+
                           |
Architectural Knowledge ---+
Base                       |
                           v
Architectural Reasoning
  |
  | evidence-labeled reasoning brief
  v
Reconstruction Planning
  |
  | modules + parameters + ordered tasks + risk gates
  v
Module Decomposition
  |
  | component groups + assembly metadata + Blender handoff order
  v
Procedural Blender Engine
  |
  | parameterized master + matched-camera renders
  v
Reference Validation
  |
  | independent scores + blocking-issue decision
  v
Printing
  |
  `-> print-ready derivative + manufacturing report
```

The workflow is gated. A downstream skill must not silently revise decisions
owned by an upstream skill.

## Repository Structure

```text
.
|-- README.md
|-- skills/
|   |-- architectural-knowledge-base/
|   |   |-- SKILL.md
|   |   |-- agents/openai.yaml
|   |   `-- references/
|   |       |-- components.md
|   |       |-- styles.md
|   |       `-- reconstruction-rules.md
|   |-- architectural-reasoning/
|   |   |-- SKILL.md
|   |   `-- agents/openai.yaml
|   |-- architecture-analysis/
|   |   |-- SKILL.md
|   |   `-- agents/openai.yaml
|   |-- reconstruction-planning/
|   |   |-- SKILL.md
|   |   `-- agents/openai.yaml
|   |-- reconstruction-workflow/
|   |   |-- SKILL.md
|   |   |-- agents/openai.yaml
|   |   `-- scripts/
|   |-- blender-reconstruction-engine/
|   |   |-- SKILL.md
|   |   |-- agents/openai.yaml
|   |   `-- references/
|   |       |-- component-generators.md
|   |       |-- parameter-schema.md
|   |       `-- output-contract.md
|   |-- blender-modeling/
|   |   |-- SKILL.md
|   |   `-- agents/openai.yaml
|   |-- reference-validation/
|   |   |-- SKILL.md
|   |   `-- agents/openai.yaml
|   |-- reconstruction-validation/
|   |   |-- SKILL.md
|   |   `-- agents/openai.yaml
|   `-- printing-preparation/
|       |-- SKILL.md
|       `-- agents/openai.yaml
`-- examples/
    `-- zhku_gate/
        `-- README.md
`-- benchmarks/
    |-- README.md
    |-- EVALUATION_PROTOCOL.md
    `-- zhku_gate/
        |-- README.md
        |-- input_references/README.md
        |-- architectural_analysis/README.md
        |-- reconstruction_plan/README.md
        |-- generated_model_metadata/README.md
        `-- validation_report/README.md
```

## Skill Responsibilities

### Architectural Knowledge Base

Provide reusable component, style, geometry, material, evidence, and validation
knowledge to reasoning, planning, and validation agents without replacing
project-specific reference evidence.

### Architectural Reasoning

Observe reference images, decompose the visible building, label every conclusion
by evidence strength, and produce a risk-aware reconstruction plan before any
Blender work begins.

### Architecture Analysis

Classify the building, decompose it into reconstructable systems, record
reference confidence, and define what must not be invented.

### Reconstruction Planning

Convert the approved reasoning brief into an executable, module-based plan with
controlled parameters, ordered modeling stages, dependencies, acceptance gates,
and explicit risk handling for Blender agents.

### Blender Reconstruction Engine

Translate an approved reconstruction plan into deterministic procedural
component-generator instructions with reusable modules, editable parameters,
manifests, and validation metadata.

### Blender Modeling

Translate an approved structural specification into a procedural,
parameter-controlled Blender construction plan and reusable asset systems.

### Reference Validation

Independently compare matched renders with architectural references, classify
differences, score silhouette, structure, and detail fidelity, and block
unsupported or identity-changing results.

### Reconstruction Validation

Compare renders with references using matched views, review geometry and
architectural logic, and issue an evidence-backed acceptance decision.

### Printing Preparation

Create a derived manufacturing plan, apply FDM or resin constraints, and define
STL validation without damaging the editable visual master.

## Core Principles

1. **Evidence before geometry.** Every important modeling decision must point to
   visible evidence, a bounded inference, or an explicit unknown.
2. **Specificity over style.** Match the photographed building, not a generic
   category such as "traditional Chinese gate."
3. **Non-destructive phases.** Preserve approved masters and create derived
   revisions for later work.
4. **Parameterized construction.** Use named dimensions and repeatable systems
   instead of unexplained manual placement.
5. **Validation at matched cameras.** Do not approve fidelity from attractive
   but unmatched views.
6. **Separate visual and print masters.** Manufacturing repair must occur on a
   derivative, never on the editable architectural source.

## Benchmark Evaluation

The benchmark framework measures whether the full skill workflow improves over
a direct `image -> model` baseline under matched inputs and independent scoring.
It measures silhouette, proportions, structure, architectural detail, and
evidence compliance. The first benchmark is the Zhongkai gate. See
[`benchmarks/README.md`](benchmarks/README.md).

## Current Scope

The Blender engine is intentionally limited to generic structural smoke tests.
It does not authorize ZHKU-GATE-001 generation, rendering, scoring, or any
claim of benchmark improvement.

The repository does not automatically reconstruct a building from images,
guarantee collectible quality, or include redistributable reference images and
model assets. Reference evidence, approved plans, and independent validation
remain required before project-specific generation or printing work.

## Minimal Engine

The executable implementation is in
[`skills/blender-reconstruction-engine/engine`](skills/blender-reconstruction-engine/engine).
It validates all parameter ranges, lock policies, dependencies, component
representation, and required traceability fields before importing Blender.
With an authorized non-benchmark input file, run it from that directory:

```text
blender --background --python run_engine.py -- input.json component_manifest.json validation_metadata.json prototype.blend
```

The included `examples/minimal_smoke_spec.json` is a generic engine fixture.
It contains no ZHKU reference data or candidate-model output. The generated
manifest contains component, parameter, and validation metadata; its status is
`generated_not_validated` until independent validation occurs.

For a local Blender integration check, run
`engine/run_gate_prototype.ps1` with an explicit `-BlenderPath`. It generates
a generic non-benchmark gate prototype and verifies that the `.blend`, component
manifest, and validation metadata exist.

## Module Decomposition

The executable decomposition compiler is
`skills/blender-reconstruction-engine/engine/run_decomposition.py`. It accepts
a plan-owned JSON module graph and emits deterministic component groups,
assembly metadata, and a Blender handoff order. It supports central structures,
side wings, roof systems, terminal modules, and printable derivatives; it does
not infer modules from images.

The Zhongkai University of Agriculture and Engineering Baiyun Campus main gate
is designated as the first documented example. See
[`examples/zhku_gate/README.md`](examples/zhku_gate/README.md).
