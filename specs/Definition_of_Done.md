# Definition of Done (DoD) — AI Feature

A release is “done” only when all items below are satisfied.

## Engineering gates
- [ ] Unit tests pass (`make test`)
- [ ] Data contract checks pass (`make data-check`)
- [ ] Eval gate passes thresholds (`make eval-gate`)
- [ ] Reproducible commands documented in README

## Specification gates
- [ ] PRD updated and reviewed
- [ ] SRS-lite updated and reviewed
- [ ] Data Spec + Data Contract updated and reviewed
- [ ] Model Spec + Eval Plan updated and reviewed
- [ ] Monitoring + Playbook updated and reviewed
- [ ] Risk/Safety updated and reviewed

## Release readiness
- [ ] Rollback plan exists
- [ ] Kill switch / safe fallback exists (documented)
- [ ] Owner and response SLAs defined
