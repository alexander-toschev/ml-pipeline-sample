from pathlib import Path
from aispec.data_contract import validate_jsonl

def test_sample_data_passes_contract():
    repo = Path(__file__).resolve().parents[1]
    valid, invalid = validate_jsonl(repo / "data" / "sample_requests.jsonl")
    assert invalid == 0
    assert valid >= 1
