# Data Contract (Schema + Invariants)

This contract is enforced by executable checks in `/src/aispec/data_contract.py` and `/tests/test_data_contract.py`.

## Required fields
- text (string, non-empty)
- lang (enum: EN, RU)
- user_id_hash (string)
- timestamp (ISO 8601)
- amount (float > 0)
- currency (enum: USD, EUR, CHF, RUB)
- store_id (string, non-empty)

## Invariants
- amount > 0
- len(text) <= 2000
- timestamp must parse as ISO 8601
- currency must be allowed
- lang must be allowed
