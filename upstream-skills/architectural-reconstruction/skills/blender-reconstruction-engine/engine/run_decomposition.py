from __future__ import annotations
import json
import sys
from pathlib import Path
from decomposition import DecompositionError, decompose, load_plan

if len(sys.argv) != 3:
    print("Usage: python run_decomposition.py input_plan.json decomposition.json", file=sys.stderr)
    raise SystemExit(2)
try:
    Path(sys.argv[2]).write_text(json.dumps(decompose(load_plan(sys.argv[1])), indent=2, sort_keys=True), encoding="utf-8")
except DecompositionError as exc:
    print(f"Decomposition failed: {exc}", file=sys.stderr)
    raise SystemExit(1)
