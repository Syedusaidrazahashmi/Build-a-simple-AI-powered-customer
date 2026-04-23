import json
import logging
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from state import AgentState
from config import config

logger = logging.getLogger(__name__)

llm = ChatOpenAI(model=config.LLM_MODEL, api_key=config.OPENAI_API_KEY, temperature=0.3)

SYSTEM = """You are a helpful customer support assistant.
Use the retrieved data to write a concise, friendly reply.
Do NOT mention 'tools', 'APIs', or internal system details.
If the data contains an 'error' key, apologise and suggest contacting support.
"""

def respond_node(state: AgentState) -> AgentState:
    prompt = (
        f"Customer message: {state['user_input']}\n\n"
        f"Retrieved data:\n{json.dumps(state.get('tool_results', {}), indent=2)}\n\n"
        "Write a helpful reply to the customer."
    )
    try:
        reply = llm.invoke([SystemMessage(content=SYSTEM), HumanMessage(content=prompt)])
        return {**state, "response": reply.content}
    except Exception as exc:
        logger.error("[RespondNode] error: %s", exc)
        return {**state, "response": "Something went wrong. Please contact support."}
