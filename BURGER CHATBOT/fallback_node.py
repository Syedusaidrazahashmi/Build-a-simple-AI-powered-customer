import logging
from state import AgentState

logger = logging.getLogger(__name__)

def fallback_node(state: AgentState) -> AgentState:
    logger.error("[FallbackNode] %s", state.get("error"))
    return {
        **state,
        "response": "I'm sorry, something unexpected happened. Please try again or email support@example.com.",
        "tool_calls": [],
        "tool_results": {},
    }
