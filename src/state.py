from typing import TypedDict, List, Optional
from langchain_core.messages import BaseMessage

class State(TypedDict):
    messages: List[BaseMessage]
    summary: Optional[str]
    followup_question: Optional[str]
    completed: bool