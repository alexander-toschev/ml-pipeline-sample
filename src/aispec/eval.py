from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, Any

import yaml

def load_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))

def load_yaml(path: Path) -> Dict[str, Any]:
    return yaml.safe_load(path.read_text(encoding="utf-8"))

def check_thresholds(metrics: Dict[str, float], thresholds: Dict[str, float], tolerances: Dict[str, str]) -> Dict[str, str]:
    results: Dict[str, str] = {}
    for k, req in thresholds.items():
        if k not in metrics:
            results[k] = "MISSING"
            continue
        op = tolerances.get(k, ">=")
        got = metrics[k]
        ok = (got >= req) if op == ">=" else (got <= req)
        results[k] = "PASS" if ok else f"FAIL (got={got} req={op}{req})"
    return results

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--metrics", required=True, type=Path)
    p.add_argument("--thresholds", required=True, type=Path)
    args = p.parse_args()

    metrics = load_json(args.metrics)
    cfg = load_yaml(args.thresholds)
    thresholds = cfg.get("metrics", {})
    tolerances = cfg.get("tolerances", {})

    results = check_thresholds(metrics, thresholds, tolerances)

    print("Eval gate results:")
    failed = False
    for k, status in results.items():
        print(f"- {k}: {status}")
        if status.startswith("FAIL") or status == "MISSING":
            failed = True
    return 0 if not failed else 1

if __name__ == "__main__":
    raise SystemExit(main())
