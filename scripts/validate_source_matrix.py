"""Validate E-CAR INTEL's six-source / three-method configuration matrix.

This is a configuration consistency check only. It does not access websites
or collect listing data.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "configs" / "sources"
MATRIX_PATH = ROOT / "configs" / "source_method_matrix.json"

EXPECTED_SOURCES = {
    "afromekina",
    "adey_market",
    "jiji_ethiopia",
    "ethiodrive",
    "cargebeya",
    "ethiocar",
}
EXPECTED_METHODS = {"static_html", "dynamic_browser", "documented_api"}


def main() -> int:
    errors: list[str] = []
    matrix = json.loads(MATRIX_PATH.read_text(encoding="utf-8"))

    source_files = sorted(SOURCE_DIR.glob("*.json"))
    configs: dict[str, dict] = {}
    for path in source_files:
        try:
            config = json.loads(path.read_text(encoding="utf-8"))
            source_id = config["source_id"]
            if source_id in configs:
                errors.append(f"Duplicate source_id: {source_id}")
            configs[source_id] = config
            if config.get("collection_enabled") is not False:
                errors.append(f"{source_id}: collection_enabled must remain false by default")
        except (json.JSONDecodeError, KeyError) as exc:
            errors.append(f"{path.name}: invalid config: {exc}")

    actual_sources = set(configs)
    if actual_sources != EXPECTED_SOURCES:
        errors.append(
            f"Source set mismatch. Expected {sorted(EXPECTED_SOURCES)}, "
            f"got {sorted(actual_sources)}"
        )

    matrix_sources = set(matrix.get("sources", []))
    matrix_methods = set(matrix.get("methods", []))
    if matrix_sources != EXPECTED_SOURCES:
        errors.append("Matrix must contain exactly the six expected sources")
    if matrix_methods != EXPECTED_METHODS:
        errors.append("Matrix must contain exactly the three required methods")

    evaluation = matrix.get("evaluation", {})
    for source_id in EXPECTED_SOURCES:
        source_methods = evaluation.get(source_id, {})
        if set(source_methods) != EXPECTED_METHODS:
            errors.append(f"{source_id}: missing one or more method results")
            continue
        for method, result in source_methods.items():
            if result.get("collection_enabled") is not False:
                errors.append(f"{source_id}/{method}: collection must remain disabled")
            if not result.get("status"):
                errors.append(f"{source_id}/{method}: missing status")

    combinations = sum(
        len(methods) for methods in evaluation.values() if isinstance(methods, dict)
    )
    if combinations != 18:
        errors.append(f"Expected 18 source/method combinations, found {combinations}")

    if errors:
        print("CONFIG VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("CONFIG VALIDATION PASSED")
    print(f"Sources: {len(configs)}")
    print(f"Methods: {len(EXPECTED_METHODS)}")
    print(f"Combinations: {combinations}")
    print("Website access performed: no")
    print("Listing records collected: 0")
    print("Collection enabled: no")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
