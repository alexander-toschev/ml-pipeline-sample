from pathlib import Path
import json
import yaml
from aispec.eval import check_thresholds

def test_eval_gate_passes_example_metrics():
    repo = Path(__file__).resolve().parents[1]
    metrics = json.loads((repo / "reports" / "metrics_example.json").read_text(encoding="utf-8"))
    cfg = yaml.safe_load((repo / "configs" / "thresholds.yaml").read_text(encoding="utf-8"))
    results = check_thresholds(metrics, cfg["metrics"], cfg.get("tolerances", {}))
    assert all(v == "PASS" for v in results.values())
