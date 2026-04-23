import logging
from langgraph.graph import StateGraph, END
from state import AgentState
from agent_node   import agent_node
from tool_node    import tool_node
from respond_node import respond_node
from fallback_node import fallback_node

logger = logging.getLogger(__name__)

def route_after_agent(state: AgentState) -> str:
    if state.get("error"):
        return "fallback_node"
    if state.get("tool_calls"):
        return "tool_node"
    return END

def build_graph():
    g = StateGraph(AgentState)
    g.add_node("agent_node",    agent_node)
    g.add_node("tool_node",     tool_node)
    g.add_node("respond_node",  respond_node)
    g.add_node("fallback_node", fallback_node)
    g.set_entry_point("agent_node")
    g.add_conditional_edges(
        "agent_node",
        route_after_agent,
        {"tool_node": "tool_node", "fallback_node": "fallback_node", END: END},
    )
    g.add_edge("tool_node",    "respond_node")
    g.add_edge("respond_node", END)
    g.add_edge("fallback_node", END)
    return g.compile()

compiled_graph = build_graph()
