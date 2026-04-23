import logging
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from state import AgentState
from tools import ALL_TOOLS
from config import config

logger = logging.getLogger(__name__)

llm            = ChatOpenAI(model=config.LLM_MODEL, api_key=config.OPENAI_API_KEY, temperature=0)
llm_with_tools = llm.bind_tools(ALL_TOOLS)

SYSTEM_PROMPT = """You are a friendly customer support assistant.

You have tools available:
- get_order_status      → use for order / shipment / delivery questions
- get_user_info         → use for account or profile questions
- create_refund_request → use when customer explicitly asks for a refund

Rules:
1. Call a tool whenever live data is needed.
2. Never make up order IDs, statuses, or user details.
3. Keep replies short, warm, and helpful.
"""

def agent_node(state: AgentState) -> AgentState:
    logger.info("[AgentNode] user_input: %s", state["user_input"])

    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    messages.extend(state.get("messages", []))
    messages.append(HumanMessage(content=state["user_input"]))

    try:
        ai_msg = llm_with_tools.invoke(messages)
    except Exception as exc:
        logger.error("[AgentNode] LLM error: %s", exc)
        return {**state, "error": str(exc), "tool_calls": [], "response": ""}

    tool_calls = ai_msg.tool_calls or []

    if tool_calls:
        logger.info("[AgentNode] Tools: %s", [t["name"] for t in tool_calls])
        return {**state, "messages": messages + [ai_msg],
                "tool_calls": tool_calls, "response": "", "error": None}

    return {**state, "messages": messages + [ai_msg],
            "tool_calls": [], "response": ai_msg.content or "", "error": None}
