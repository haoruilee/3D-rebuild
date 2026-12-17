---
name: reconstruction-workflow
description: Orchestrate the repository's evidence-led architectural reconstruction skills from references through printing. Use when coordinating stage handoffs, validating required artifacts, routing missing evidence or failed validation, or preparing an approved plan for decomposition and Blender generation.
---

# Reconstruction Workflow

Use this skill to coordinate existing project skills. It does not inspect images,
generate models, run Blender, assign fidelity scores, or bypass a stage gate.

## Pipeline and Handoffs

| Stage | Required input | Generated output | Gate | Failure state |
|---|---|---|---|---|
| Architectural Analysis | Registered architectural images/references | `analysis_register` | `reference_coverage=pass` | `request_more_evidence` |
| Architectural Reasoning | `analysis_register` | `reasoning_brief` | evidence labels and readiness | `hold_unknown_geometry` |
| Knowledge Base Lookup | `reasoning_brief` | `knowledge_lookup` | source rules recorded | `request_knowledge_scope` |
| Reconstruction Planning | reasoning + knowledge outputs | `reconstruction_plan` | readiness executable or controlled risks | `return_to_reasoning` |
| Architectural Decomposition | approved plan | `assembly_metadata`, `component_groups` | ownership and dependency graph pass | `return_to_planning` |
| Blender Reconstruction Engine | decomposition + engine parameters | `component_manifest`, `parameter_manifest`, `validation_metadata` | no held parameter or lock violation | `return_to_planning` |
| Reference Validation | references + engine outputs | `validation_report` | independent decision passes | `return_to_planning` |
| Printing Preparation | approved visual source + decomposition metadata | `print_preparation_report` | printable modules declared | `hold_print_preparation` |

## Decision Rules

- Missing or incomplete references: stop at analysis and request evidence.
- Unknown geometry or held parameter: do not invent geometry; return a hold.
- A failed reference-validation decision: return to reconstruction planning; do
  not continue to printing.
- Printing requires completed decomposition with `assembly_metadata` and at
  least one printable module.
- Never update benchmark results or treat a workflow check as a quality score.

## Execute the Gate Check

Run the deterministic checker with a JSON workflow state:

```text
python scripts/validate_workflow.py workflow_state.json workflow_decision.json
```

The result gives `next_stage`, `decision`, and missing artifacts. Advance only
when `decision` is `advance`. Supply real stage artifacts; labels alone do not
authorize Blender or model generation.
