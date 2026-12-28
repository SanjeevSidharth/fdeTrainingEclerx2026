"""Local redaction helpers. Account numbers must never appear in logs or traces (3.7).

Bedrock Guardrails is the primary control; this is defence in depth.
"""

import re

# Long digit runs (account numbers) and IBAN-like strings.
_PATTERNS = [
    re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{10,30}\b"),
    re.compile(r"\b\d{8,}\b"),
]


def redact(text: str, mask: str = "[REDACTED]") -> str:
    for pat in _PATTERNS:
        text = pat.sub(mask, text)
    return text
