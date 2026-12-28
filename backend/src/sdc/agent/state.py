"""Typed agent state passed between graph nodes."""

from typing import TypedDict

from sdc.domain.models import TradeBreak, TriageResult


class AgentState(TypedDict, total=False):
    brk: TradeBreak
    triage: TriageResult
    sop_passages: list[dict]  # {"doc": ..., "section": ..., "text": ...}
    trade: dict
    ssi: dict
    proposal: str
    draft_message: str
    approved: bool | None
    steps: int  # step budget counter
    log: list[str]
