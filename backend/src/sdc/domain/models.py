"""Core domain types shared across the agent, API and evals."""

from enum import StrEnum

from pydantic import BaseModel, Field


class BreakType(StrEnum):
    SSI_MISMATCH = "ssi_mismatch"
    ALLOCATION = "missing_or_wrong_allocation"
    PRICE_QUANTITY = "price_or_quantity_mismatch"
    UNMATCHED_CONFIRMATION = "unmatched_confirmation"
    CORPORATE_ACTION = "corporate_action_impact"
    INSUFFICIENT_SECURITIES = "insufficient_securities"
    UNKNOWN = "unknown"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TradeBreak(BaseModel):
    """A single break as it arrives from the daily break file or an email."""

    break_id: str
    trade_id: str
    counterparty: str
    description: str = Field(description="Free-text description or email body")


class TriageResult(BaseModel):
    """Structured triage output (Sprint 2, increment 2.1)."""

    break_id: str
    break_type: BreakType
    severity: Severity
    missing_fields: list[str] = Field(default_factory=list)
    next_step: str
    confidence: float = Field(ge=0.0, le=1.0)
    requires_approval: bool = True
