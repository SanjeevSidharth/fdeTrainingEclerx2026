"""Build the LangGraph state graph. Human approval is an interrupt before ``act``."""

from sdc.agent import nodes
from sdc.agent.state import AgentState


def build_graph():  # pragma: no cover - needs the `agent` extra
    from langgraph.checkpoint.memory import MemorySaver
    from langgraph.graph import END, START, StateGraph

    g = StateGraph(AgentState)
    for name in ("intake", "classify", "retrieve_sop", "lookup", "propose", "act"):
        g.add_node(name, getattr(nodes, name))
    g.add_edge(START, "intake")
    g.add_edge("intake", "classify")
    g.add_edge("classify", "retrieve_sop")
    g.add_edge("retrieve_sop", "lookup")
    g.add_edge("lookup", "propose")
    g.add_edge("propose", "act")
    g.add_edge("act", END)
    # Pause before any outbound message or write (four-eyes).
    return g.compile(checkpointer=MemorySaver(), interrupt_before=["act"])
