import json
import unittest
from pathlib import Path

from contracts import EngineInputError, load_spec, prepare_execution


ROOT = Path(__file__).resolve().parents[1]
SMOKE_SPEC = ROOT / "examples" / "minimal_smoke_spec.json"
GATE_PROTOTYPE = ROOT / "examples" / "nonbenchmark_gate_prototype.json"


class ContractTests(unittest.TestCase):
    def test_smoke_spec_is_deterministic_and_dependency_ordered(self):
        first = prepare_execution(load_spec(SMOKE_SPEC))
        second = prepare_execution(load_spec(SMOKE_SPEC))
        self.assertEqual(first["input_manifest_hash"], second["input_manifest_hash"])
        self.assertEqual([item["component_id"] for item in first["ordered_components"]], ["COLUMN-001", "FACADE-001", "BEAM-001", "ROOF-001"])
        self.assertEqual(len(first["parameter_manifest"]), 13)

    def test_held_parameter_fails_before_blender_execution(self):
        spec = json.loads(SMOKE_SPEC.read_text(encoding="utf-8"))
        spec["parameters"]["ROOF-RISE"]["lock_policy"] = "HOLD"
        with self.assertRaises(EngineInputError):
            prepare_execution(spec)

    def test_dependency_cycle_fails_before_blender_execution(self):
        spec = json.loads(SMOKE_SPEC.read_text(encoding="utf-8"))
        spec["components"][0]["dependencies"] = ["ROOF-001"]
        with self.assertRaises(EngineInputError):
            prepare_execution(spec)

    def test_nonbenchmark_gate_prototype_has_all_minimal_generators(self):
        prepared = prepare_execution(load_spec(GATE_PROTOTYPE))
        self.assertEqual({item["generator"] for item in prepared["ordered_components"]}, {"column", "beam", "facade", "roof"})
        self.assertEqual(len(prepared["ordered_components"]), 6)


if __name__ == "__main__":
    unittest.main()
