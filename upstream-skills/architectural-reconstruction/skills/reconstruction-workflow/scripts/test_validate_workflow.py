import unittest
from validate_workflow import validate_workflow


class WorkflowTests(unittest.TestCase):
    def test_missing_references_requests_evidence(self):
        result = validate_workflow({"project_id": "TEST", "stages": {}})
        self.assertEqual(result["next_stage"], "architectural_analysis")
        self.assertEqual(result["reason"], "request_more_evidence")

    def test_unknown_geometry_is_held(self):
        state = {"project_id": "TEST", "stages": {"architectural_analysis": {"status": "complete", "artifacts": ["reference_inventory", "analysis_register"]}, "architectural_reasoning": {"unknown_geometry": True}}}
        self.assertEqual(validate_workflow(state)["decision"], "hold")

    def test_validation_failure_returns_to_planning(self):
        state = {"project_id": "TEST", "stages": {"reference_validation": {"status": "failed"}}}
        self.assertEqual(validate_workflow(state)["next_stage"], "reconstruction_planning")

    def test_printing_needs_printable_modules(self):
        artifacts = {"reference_inventory", "analysis_register", "reasoning_brief", "knowledge_lookup", "reconstruction_plan", "assembly_metadata", "component_groups", "component_manifest", "parameter_manifest", "validation_metadata", "validation_report", "print_preparation_report"}
        state = {"project_id": "TEST", "stages": {name: {"status": "complete", "artifacts": [produced]} for name, _, produced in __import__('validate_workflow').STAGES}}
        state["stages"]["architectural_analysis"]["artifacts"] = ["reference_inventory", "analysis_register"]
        state["stages"]["architectural_decomposition"]["artifacts"] = ["assembly_metadata", "component_groups"]
        state["stages"]["blender_reconstruction_engine"]["artifacts"] = ["component_manifest", "parameter_manifest", "validation_metadata"]
        state["stages"]["architectural_decomposition"]["printable_module_count"] = 0
        self.assertEqual(validate_workflow(state)["decision"], "hold")
