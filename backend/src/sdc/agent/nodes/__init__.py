"""Graph nodes. Reference flow (Appendix A2):
intake -> classify -> extract -> retrieve_sop -> lookup -> propose -> approve -> act -> log
Each node takes AgentState and returns a partial state update.
"""

from sdc.agent.state import AgentState

MAX_STEPS = 12


def _tick(state: AgentState, name: str) -> dict:
    steps = state.get("steps", 0) + 1
    if steps > MAX_STEPS:
        raise RuntimeError(f"Step budget exceeded at node {name}")
    return {"steps": steps, "log": [*state.get("log", []), name]}


def intake(state: AgentState) -> dict:
    return _tick(state, "intake")


def classify(state: AgentState) -> dict:
    # TODO(2.1): call the triage classifier
    return _tick(state, "classify")


def retrieve_sop(state: AgentState) -> dict:
    # TODO(2.3): query Bedrock Knowledge Base, keep doc+section citations
    return _tick(state, "retrieve_sop")


def lookup(state: AgentState) -> dict:
    # TODO(2.7): call trade_lookup / ssi_lookup through MCP
    return _tick(state, "lookup")


def propose(state: AgentState) -> dict:
    # TODO: propose resolution and draft counterparty message
    return _tick(state, "propose")


def act(state: AgentState) -> dict:
    # TODO(2.8/3.4): only runs after human approval; send message or write batch file
    return _tick(state, "act")
