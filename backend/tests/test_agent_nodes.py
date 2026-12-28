import pytest

from sdc.agent import nodes


def test_nodes_track_steps_and_log():
    state = {}
    for fn in (nodes.intake, nodes.classify, nodes.retrieve_sop):
        state |= fn(state)
    assert state["steps"] == 3
    assert state["log"] == ["intake", "classify", "retrieve_sop"]


def test_step_budget_enforced():
    with pytest.raises(RuntimeError, match="Step budget"):
        nodes.intake({"steps": nodes.MAX_STEPS})
