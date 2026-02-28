from ..state import State

from langgraph.types import interrupt

def review_or_followup(state: State):
    if state["completed"]:
        return interrupt({
            "type": "confirmation",
            "message": f"""
Here is my understanding of your LinkedIn post:

{state['summary']}

Does this look correct? Should I proceed with writing it?
"""
        })
    else:
        return interrupt({
            "type": "followup",
            "message": state["followup_question"]
        })