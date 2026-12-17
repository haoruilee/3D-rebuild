"""Input validation and metadata construction independent of Blender."""

from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from pathlib import Path
from typing import Any


ENGINE_VERSION = "0.1.0"
SUPPORTED_GENERATORS = {"column", "beam", "roof", "facade"}
REPRESENTATION_TYPES = {"GEOMETRY", "MATERIAL", "HYBRID", "OMIT", "HOLD"}


class EngineInputError(ValueError):
    """Raised when an input cannot be generated safely."""


def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _required(record: dict[str, Any], field: str, label: str) -> Any:
    value = record.get(field)
    if value is None or value == "":
        raise EngineInputError(f"{label}: missing required field '{field}'")
    return value


def _number(value: Any, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise EngineInputError(f"{label}: expected a number")
    return float(value)


def _vec3(value: Any, label: str) -> list[float]:
    if not isinstance(value, list) or len(value) != 3:
        raise EngineInputError(f"{label}: expected a three-value coordinate")
    return [_number(part, label) for part in value]


def _validate_parameter(parameter_id: str, record: dict[str, Any]) -> None:
    label = f"parameter '{parameter_id}'"
    _number(_required(record, "value", label), label)
    _required(record, "unit", label)
    minimum = _number(_required(record, "minimum", label), label)
    maximum = _number(_required(record, "maximum", label), label)
    value = _number(record["value"], label)
    if minimum > maximum or not minimum <= value <= maximum:
        raise EngineInputError(f"{label}: value must be within its declared range")
    if record.get("estimate_status") == "UNRESOLVED" or record.get("lock_policy") == "HOLD":
        raise EngineInputError(f"{label}: unresolved or held parameters cannot be generated")
    if record.get("lock_policy") not in {"LOCKED", "TUNABLE"}:
        raise EngineInputError(f"{label}: lock_policy must be LOCKED or TUNABLE")


def _validate_component(component: dict[str, Any], component_ids: set[str], parameters: dict[str, Any]) -> None:
    component_id = _required(component, "component_id", "component")
    label = f"component '{component_id}'"
    generator = _required(component, "generator", label)
    if generator not in SUPPORTED_GENERATORS:
        raise EngineInputError(f"{label}: unsupported generator '{generator}'")
    representation = _required(component, "representation_type", label)
    if representation not in REPRESENTATION_TYPES:
        raise EngineInputError(f"{label}: unsupported representation '{representation}'")
    if representation in {"HOLD", "OMIT", "MATERIAL"}:
        raise EngineInputError(f"{label}: this minimal engine only generates GEOMETRY or HYBRID components")
    _required(component, "module_id", label)
    _required(component, "name", label)
    _required(component, "material_id", label)
    _vec3(_required(component, "location", label), label)
    if not isinstance(component.get("parameter_ids"), list) or not component["parameter_ids"]:
        raise EngineInputError(f"{label}: parameter_ids must be a non-empty list")
    for parameter_id in component["parameter_ids"]:
        if parameter_id not in parameters:
            raise EngineInputError(f"{label}: unknown parameter '{parameter_id}'")
    for dependency in component.get("dependencies", []):
        if dependency not in component_ids:
            raise EngineInputError(f"{label}: unknown dependency '{dependency}'")


def load_spec(path: str | Path) -> dict[str, Any]:
    """Load and validate an engine input document without importing bpy."""
    source_path = Path(path)
    try:
        spec = json.loads(source_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise EngineInputError(f"invalid JSON in {source_path}: {exc.msg}") from exc
    if not isinstance(spec, dict):
        raise EngineInputError("engine input must be a JSON object")
    return validate_spec(spec)


def validate_spec(spec: dict[str, Any]) -> dict[str, Any]:
    """Validate required safety and traceability fields and return a copy."""
    validated = deepcopy(spec)
    _required(validated, "project_id", "engine input")
    _required(validated, "coordinate_system", "engine input")
    if validated.get("units") != "mm":
        raise EngineInputError("engine input: units must be explicit and currently supported as 'mm'")
    parameters = _required(validated, "parameters", "engine input")
    components = _required(validated, "components", "engine input")
    if not isinstance(parameters, dict) or not isinstance(components, list):
        raise EngineInputError("engine input: parameters must be an object and components must be a list")
    for parameter_id, record in parameters.items():
        if not isinstance(record, dict):
            raise EngineInputError(f"parameter '{parameter_id}': expected an object")
        _validate_parameter(parameter_id, record)
    component_ids = set()
    for component in components:
        if not isinstance(component, dict):
            raise EngineInputError("component: expected an object")
        component_id = _required(component, "component_id", "component")
        if component_id in component_ids:
            raise EngineInputError(f"duplicate component_id '{component_id}'")
        component_ids.add(component_id)
    for component in components:
        _validate_component(component, component_ids, parameters)
    return validated


def prepare_execution(spec: dict[str, Any]) -> dict[str, Any]:
    """Make deterministic execution ordering and parameter metadata."""
    spec = validate_spec(spec)
    pending = {item["component_id"]: item for item in spec["components"]}
    ordered: list[dict[str, Any]] = []
    resolved: set[str] = set()
    while pending:
        ready = sorted(
            (item for item in pending.values() if set(item.get("dependencies", [])) <= resolved),
            key=lambda item: item["component_id"],
        )
        if not ready:
            raise EngineInputError("component dependency graph contains a cycle")
        for item in ready:
            ordered.append(item)
            resolved.add(item["component_id"])
            del pending[item["component_id"]]
    source_hash = hashlib.sha256(_canonical_json(spec).encode("utf-8")).hexdigest()
    parameter_manifest = [
        {"parameter_id": parameter_id, **record,
         "dependent_components": sorted(c["component_id"] for c in ordered if parameter_id in c["parameter_ids"]),
         "engine_parameter_path": f"parameters.{parameter_id}"}
        for parameter_id, record in sorted(spec["parameters"].items())
    ]
    return {"spec": spec, "ordered_components": ordered, "input_manifest_hash": source_hash,
            "parameter_manifest": parameter_manifest}
