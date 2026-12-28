import json
from unittest.mock import MagicMock

import pytest

from sdc.domain.models import BreakType, TradeBreak
from sdc.llm.bedrock import ConverseResponse
from sdc.triage import BedrockClassifier, RuleBasedClassifier


@pytest.mark.parametrize(
    ("description", "expected"),
    [
        ("SSI mismatch on custodian account", BreakType.SSI_MISMATCH),
        ("Block trade allocation missing for two accounts", BreakType.ALLOCATION),
        ("Confirmation price differs from booked price", BreakType.PRICE_QUANTITY),
        ("Counterparty has not affirmed, trade unmatched", BreakType.UNMATCHED_CONFIRMATION),
        ("Dividend record date affects entitlement", BreakType.CORPORATE_ACTION),
        (
            "Insufficient securities, seller short on settlement date",
            BreakType.INSUFFICIENT_SECURITIES,
        ),
        ("something odd happened", BreakType.UNKNOWN),
    ],
)
def test_rule_based_classifier(description, expected):
    brk = TradeBreak(break_id="B", trade_id="T", counterparty="C", description=description)
    assert RuleBasedClassifier().triage(brk).break_type == expected


def _resp(text: str) -> ConverseResponse:
    return ConverseResponse(text=text, input_tokens=10, output_tokens=5)


def test_bedrock_classifier_parses_json(ssi_break):
    llm = MagicMock()
    llm.converse.return_value = _resp(
        json.dumps(
            {
                "break_type": "ssi_mismatch",
                "severity": "medium",
                "missing_fields": [],
                "next_step": "Check SSI database",
                "confidence": 0.9,
            }
        )
    )
    result = BedrockClassifier(llm).triage(ssi_break)
    assert result.break_type == BreakType.SSI_MISMATCH
    assert result.confidence == 0.9


def test_bedrock_classifier_retries_then_fails(ssi_break):
    llm = MagicMock()
    llm.converse.return_value = _resp("not json")
    with pytest.raises(ValueError, match="invalid triage JSON"):
        BedrockClassifier(llm, max_retries=1).triage(ssi_break)
    assert llm.converse.call_count == 2
