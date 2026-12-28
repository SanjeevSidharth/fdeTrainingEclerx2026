"""Offline eval runner (Sprint 4, increment 4.2).

Usage (from repo root):
    uv run --project backend python evals/run_evals.py [--min-accuracy 0.8]

Exits non-zero when accuracy is below the threshold so CI can block the PR (4.6).
"""

import argparse
import json
import sys
from pathlib import Path

from sdc.config import get_settings
from sdc.domain.models import TradeBreak
from sdc.triage import build_classifier

GOLDEN = Path(__file__).parent / "golden_set.jsonl"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-accuracy", type=float, default=0.0)
    args = parser.parse_args()

    classifier = build_classifier(get_settings())
    cases = [json.loads(line) for line in GOLDEN.read_text().splitlines() if line.strip()]
    correct = 0
    for case in cases:
        result = classifier.triage(TradeBreak(**case["break"]))
        ok = result.break_type == case["expected_break_type"]
        correct += ok
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}: got={result.break_type}")

    accuracy = correct / len(cases)
    print(f"\nbreak_type accuracy: {accuracy:.2%} ({correct}/{len(cases)})")
    return 0 if accuracy >= args.min_accuracy else 1


if __name__ == "__main__":
    sys.exit(main())
