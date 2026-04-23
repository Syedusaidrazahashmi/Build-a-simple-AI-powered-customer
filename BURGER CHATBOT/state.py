from typing import Optional
from typing_extensions import TypedDict

class AgentState(TypedDict):
    user_input:   str
    messages:     list
    intent:       str
    tool_calls:   list
    tool_results: dict
    response:     str
    error:        Optional[str]
