from pydantic import BaseModel, field_validator
from typing import Optional


class ActionRequest(BaseModel):
    action: str  # APPROVE or REJECT

    @field_validator("action")
    @classmethod
    def validate_action(cls, v: str) -> str:
        v = v.upper()
        if v not in ("APPROVE", "REJECT"):
            raise ValueError("action must be 'APPROVE' or 'REJECT'")
        return v


class TransactionState(BaseModel):
    amount: int
    is_fraud: int


class ResetResponse(BaseModel):
    state: TransactionState


class StepResponse(BaseModel):
    transaction: TransactionState
    action: str
    reward: int
    done: bool


class ErrorResponse(BaseModel):
    error: str
