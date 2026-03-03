# Monitoring & Incident Playbook

## 1. What to Monitor
- System: latency p95, error rate, throughput
- Data: drift indicators, schema violations
- Model: proxy quality, delayed-label evaluation
- Cost: per-request cost, daily budget

## 2. Alerts and Thresholds
- Alert A:
- Alert B:

## 3. Ownership & SLAs
- On-call owner:
- Response time:

## 4. Incident Steps (Checklist)
1. Check data source health
2. Compare model/data versions
3. Enable fallback / kill switch if needed
4. Rollback if thresholds violated
5. Postmortem and update specs/tests
