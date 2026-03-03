# AI Spec Pack — Sample Repository (Lecture 2)

A production-style skeleton repo for **AI Feature Lifecycle & Artifacts**.

## What's inside
- `specs/` — PRD, SRS-lite, Data Spec, Data Contract, Model Spec, Eval Plan, Risk/Safety, Monitoring Playbook, DoD
- `src/aispec/` — executable gates: **data contract validator** + **eval gate**
- `tests/` — pytest tests
- `.github/workflows/ci.yml` — GitHub Actions CI running gates
- `configs/thresholds.yaml` — example release thresholds
- `data/sample_requests.jsonl` — sample input records
- `reports/metrics_example.json` — sample metrics used by eval gate

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
pip install -e .

make test
make data-check
make eval-gate
```

## Delivery definition
A release is acceptable when:
- Data contract checks pass
- Eval gate passes thresholds in `configs/thresholds.yaml`
- Tests are green in CI
- Specs are present and updated (see `specs/Definition_of_Done.md`)
