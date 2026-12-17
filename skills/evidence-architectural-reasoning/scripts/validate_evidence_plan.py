#!/usr/bin/env python3
"""Validate an evidence-graded reconstruction_plan.json before 3D modeling."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

MODULE_ID_RE = re.compile(r"^(FND|COL|BEAM|WALL|ROOF|DEC)-[A-Z0-9_]+$")
VALID_EVIDENCE = {"CONFIRMED", "INFERRED", "CONJECTURAL", "UNKNOWN"}
VALID_PRIORITY = {"P0", "P1", "P2", "P3", "HOLD"}


def validate_plan(plan: dict) -> list[str]:
    errors: list[str] = []
    for req in ("building_id", "building_name", "target_epoch", "readiness", "references", "modules"):
        if req not in plan:
            errors.append(f"Missing required top-level field: {req}")
    if errors:
        return errors

    viewed_refs = {
        r["ref_id"]
        for r in plan.get("references", [])
        if isinstance(r, dict) and r.get("ref_id") and r.get("viewed") is True
    }
    if not viewed_refs:
        errors.append("At least one reference must have 'viewed': true.")

    has_p0 = False
    for idx, mod in enumerate(plan.get("modules", [])):
        mid = mod.get("module_id", f"index_{idx}")
        if not MODULE_ID_RE.match(mid):
            errors.append(f"Module '{mid}' does not match prefix pattern (FND|COL|BEAM|WALL|ROOF|DEC)-*.")

        ev = mod.get("evidence_class")
        pr = mod.get("priority")
        basis = str(mod.get("evidence_basis") or "").strip()

        if ev not in VALID_EVIDENCE:
            errors.append(f"Module '{mid}' has invalid evidence_class: {ev}")
        if pr not in VALID_PRIORITY:
            errors.append(f"Module '{mid}' has invalid priority: {pr}")
        if len(basis) < 5:
            errors.append(f"Module '{mid}' has empty or too-short evidence_basis.")

        if pr == "P0":
            has_p0 = True

        # Guard 1: UNKNOWN evidence cannot be scheduled into active modeling (P0-P3)
        if ev == "UNKNOWN" and pr != "HOLD":
            errors.append(f"Module '{mid}' is UNKNOWN and must have priority 'HOLD' (got '{pr}').")

        # Guard 2: CONFIRMED modules must cite at least one viewed ref_id
        if ev == "CONFIRMED" and not any(ref_id in basis for ref_id in viewed_refs):
            errors.append(
                f"Module '{mid}' is marked CONFIRMED, so evidence_basis must cite a viewed ref_id in {sorted(viewed_refs)}."
            )

        # Guard 3: INFERRED / CONJECTURAL modules must keep parameters editable
        if ev in ("INFERRED", "CONJECTURAL"):
            for pname, pspec in (mod.get("parameters") or {}).items():
                if not pspec.get("editable", False):
                    errors.append(
                        f"Module '{mid}' ({ev}) parameter '{pname}' must set 'editable': true."
                    )

    if not has_p0 and plan.get("readiness") != "NOT_READY":
        errors.append("Plan has no P0 identity-critical module but readiness is not NOT_READY.")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", required=True, help="Path to reconstruction_plan.json")
    args = parser.parse_args()

    plan = json.loads(pathlib.Path(args.plan).read_text(encoding="utf-8"))
    errors = validate_plan(plan)
    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        raise SystemExit(1)

    counts: dict[str, int] = {}
    for mod in plan["modules"]:
        ev = mod["evidence_class"]
        counts[ev] = counts.get(ev, 0) + 1
    print(f"OK: {plan['building_name']} ({plan['target_epoch']}) [{plan['readiness']}] -> {counts}")


if __name__ == "__main__":
    main()
