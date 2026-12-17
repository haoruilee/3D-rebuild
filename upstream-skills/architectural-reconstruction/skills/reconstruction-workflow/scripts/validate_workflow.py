"""Validate ordered handoffs for the architectural reconstruction workflow."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

STAGES = (
    ("architectural_analysis", ("reference_inventory",), "analysis_register"),
    ("architectural_reasoning", ("analysis_register",), "reasoning_brief"),
    ("knowledge_base_lookup", ("reasoning_brief",), "knowledge_lookup"),
    ("reconstruction_planning", ("reasoning_brief", "knowledge_lookup"), "reconstruction_plan"),
    ("architectural_decomposition", ("reconstruction_plan",), "assembly_metadata"),
    ("blender_reconstruction_engine", ("assembly_metadata", "component_groups"), "component_manifest"),
    ("reference_validation", ("component_manifest", "parameter_manifest", "validation_metadata"), "validation_report"),
    ("printing_preparation", ("validation_report", "assembly_metadata"), "print_preparation_report"),
)


def _artifact_set(stages: dict[str, Any]) -> set[str]:
    return {artifact for state in stages.values() if state.get("status") == "complete" for artifact in state.get("artifacts", [])}


def validate_workflow(state: dict[str, Any]) -> dict[str, Any]:
    """Return the sole permissible next action; never execute downstream work."""
    if not isinstance(state, dict) or not state.get("project_id") or not isinstance(state.get("stages"), dict):
        raise ValueError("state requires project_id and stages object")
    stages = state["stages"]
    if stages.get("reference_validation", {}).get("status") == "failed":
        return {"decision": "hold", "next_stage": "reconstruction_planning", "reason": "reference_validation failed", "missing_artifacts": []}
    artifacts = _artifact_set(stages)
    for name, required, produced in STAGES:
        stage = stages.get(name, {})
        if stage.get("status") == "failed":
            target = "reconstruction_planning" if name == "reference_validation" else name
            return {"decision": "hold", "next_stage": target, "reason": f"{name} failed", "missing_artifacts": []}
        if stage.get("unknown_geometry") or stage.get("held_parameters"):
            return {"decision": "hold", "next_stage": name, "reason": "unknown geometry or held parameters; do not invent", "missing_artifacts": []}
        missing = sorted(set(required) - artifacts)
        if missing:
            reason = "request_more_evidence" if name == "architectural_analysis" else "required handoff artifacts are missing"
            return {"decision": "hold", "next_stage": name, "reason": reason, "missing_artifacts": missing}
        if stage.get("status") != "complete" or produced not in stage.get("artifacts", []):
            reason = "request_more_evidence" if name == "architectural_analysis" else "stage output is not complete"
            return {"decision": "advance", "next_stage": name, "reason": reason, "missing_artifacts": [produced]}
    decomposition = stages["architectural_decomposition"]
    if not decomposition.get("printable_module_count", 0):
        return {"decision": "hold", "next_stage": "printing_preparation", "reason": "printing requires printable module metadata", "missing_artifacts": []}
    return {"decision": "complete", "next_stage": None, "reason": "all workflow handoffs complete", "missing_artifacts": []}


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python validate_workflow.py workflow_state.json workflow_decision.json", file=sys.stderr)
        return 2
    try:
        state = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        result = validate_workflow(state)
        Path(sys.argv[2]).write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    except (ValueError, json.JSONDecodeError) as exc:
        print(f"Workflow validation failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
