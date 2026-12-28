"""Legacy Settlement Core integration (Sprint 3, increment 3.4).

Settlement Core has no API: we write a batch file to an S3 drop folder and read a
response file back later. Only approved instructions may be written.
"""

import csv
import io
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class SettlementInstruction:
    break_id: str
    trade_id: str
    action: str
    approved_by: str


def render_batch_file(instructions: list[SettlementInstruction]) -> str:
    if any(not i.approved_by for i in instructions):
        raise ValueError("Every instruction must be approved before writing the batch file")
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=["break_id", "trade_id", "action", "approved_by"])
    writer.writeheader()
    for i in instructions:
        writer.writerow(asdict(i))
    return buf.getvalue()
