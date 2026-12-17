import json
import unittest
from pathlib import Path
from decomposition import DecompositionError, decompose, load_plan

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "examples" / "generic_building_decomposition.json"

class DecompositionTests(unittest.TestCase):
    def test_required_module_types_and_order(self):
        result = decompose(load_plan(FIXTURE))
        self.assertEqual(result["blender_handoff"]["assembly_order"], ["MOD-CENTRAL", "MOD-WING-L", "MOD-WING-R", "MOD-ROOF", "MOD-TERMINAL-L", "MOD-TERMINAL-R", "MOD-PRINT-CENTRAL"])
        self.assertEqual({group["module_type"] for group in result["module_groups"]}, {"CENTRAL_STRUCTURE", "SIDE_WING", "ROOF_SYSTEM", "TERMINAL_MODULE", "PRINTABLE_MODULE"})
    def test_rejects_shared_component(self):
        plan = json.loads(FIXTURE.read_text(encoding="utf-8"))
        plan["modules"][1]["component_ids"].append("CENTRAL-BEAM")
        with self.assertRaises(DecompositionError): decompose(plan)
    def test_rejects_printable_without_visual_source(self):
        plan = json.loads(FIXTURE.read_text(encoding="utf-8"))
        plan["modules"][-1]["source_module_ids"] = ["MOD-PRINT-CENTRAL"]
        with self.assertRaises(DecompositionError): decompose(plan)
