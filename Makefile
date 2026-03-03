.PHONY: test data-check eval-gate all

test:
	pytest -q

data-check:
	python -m aispec.data_contract data/sample_requests.jsonl

eval-gate:
	python -m aispec.eval --metrics reports/metrics_example.json --thresholds configs/thresholds.yaml

all: test data-check eval-gate
