from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field, field_validator
from dateutil.parser import isoparse

AllowedLang = Literal["EN", "RU"]
AllowedCurrency = Literal["USD", "EUR", "CHF", "RUB"]

class RequestRecord(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)
    lang: AllowedLang
    user_id_hash: str = Field(..., min_length=8, max_length=128)
    timestamp: str
    amount: float
    currency: AllowedCurrency
    store_id: str = Field(..., min_length=1, max_length=128)

    @field_validator("timestamp")
    @classmethod
    def timestamp_must_be_iso8601(cls, v: str) -> str:
        isoparse(v)
        return v

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("amount must be > 0")
        return v
