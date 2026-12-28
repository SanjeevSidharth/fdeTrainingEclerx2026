import pytest

from sdc.integrations.settlement_batch import SettlementInstruction, render_batch_file


def test_render_batch_file():
    out = render_batch_file([SettlementInstruction("B1", "T1", "update_ssi", "analyst.a")])
    assert out.splitlines()[0] == "break_id,trade_id,action,approved_by"
    assert "B1,T1,update_ssi,analyst.a" in out


def test_unapproved_instruction_is_rejected():
    with pytest.raises(ValueError):
        render_batch_file([SettlementInstruction("B1", "T1", "update_ssi", "")])
