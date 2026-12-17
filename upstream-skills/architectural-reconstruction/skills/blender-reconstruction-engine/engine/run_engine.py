"""Blender entry point: blender --background --python run_engine.py -- input.json manifest.json"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# Blender 5.x does not guarantee that a direct --python script's directory is
# present on sys.path. Keep local engine imports explicit and deterministic.
SCRIPT_DIRECTORY = str(Path(__file__).resolve().parent)
if SCRIPT_DIRECTORY not in sys.path:
    sys.path.insert(0, SCRIPT_DIRECTORY)

try:  # Supports `python -m engine.run_engine` in addition to Blender scripts.
    from .contracts import EngineInputError, load_spec, prepare_execution
    from .blender_runtime import execute, save_blend
except ImportError:  # pragma: no cover - Blender runs this file as a script
    from contracts import EngineInputError, load_spec, prepare_execution
    from blender_runtime import execute, save_blend


def main() -> int:
    arguments = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(arguments) != 4:
        print("Usage: blender --background --python run_engine.py -- input.json manifest.json validation.json prototype.blend", file=sys.stderr)
        return 2
    try:
        prepared = prepare_execution(load_spec(arguments[0]))
        manifest = execute(prepared)
        Path(arguments[3]).parent.mkdir(parents=True, exist_ok=True)
        save_blend(arguments[3])
        Path(arguments[1]).parent.mkdir(parents=True, exist_ok=True)
        Path(arguments[1]).write_text(json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8")
        Path(arguments[2]).parent.mkdir(parents=True, exist_ok=True)
        Path(arguments[2]).write_text(json.dumps(manifest["validation_metadata"], indent=2, sort_keys=True), encoding="utf-8")
    except (EngineInputError, RuntimeError) as exc:
        print(f"Engine failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
