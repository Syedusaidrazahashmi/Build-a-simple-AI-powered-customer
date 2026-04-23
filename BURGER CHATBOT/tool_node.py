import json
import logging
from state import AgentState
from tools import ALL_TOOLS

logger = logging.getLogger(__name__)

TOOL_REGISTRY = {t.name: t for t in ALL_TOOLS}

def tool_node(state: AgentState) -> AgentState:
    tool_results = {}

    for call in state.get("tool_calls", []):
        name = call["name"]
        args = call.get("args", {})
        logger.info("[ToolNode] Running %s args=%s", name, args)

        if name not in TOOL_REGISTRY:
            tool_results[name] = {"error": f"Unknown tool: {name}"}
            continue
        try:
            raw = TOOL_REGISTRY[name].invoke(args)
            tool_results[name] = json.loads(raw)
        except Exception as exc:
            logger.error("[ToolNode] %s failed: %s", name, exc)
            tool_results[name] = {"error": str(exc)}

    return {**state, "tool_results": tool_results}
