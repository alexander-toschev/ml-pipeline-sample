from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Tuple

from .schemas import RequestRecord

def validate_jsonl(path: Path) -> Tuple[int, int]:
    valid = 0
    invalid = 0
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
            RequestRecord.model_validate(obj)
            valid += 1
        except Exception as e:
            invalid += 1
            print(f"[INVALID] line={i} error={e}", file=sys.stderr)
    return valid, invalid

def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python -m aispec.data_contract <path_to_jsonl>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr)
        return 2
    valid, invalid = validate_jsonl(path)
    print(f"Data contract check: valid={valid} invalid={invalid}")
    return 0 if invalid == 0 else 1

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
