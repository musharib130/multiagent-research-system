from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from ..llm import llm
from ..validate_output import ValidationOutput
from ..state import State

structured_llm = llm.with_structured_output(ValidationOutput)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert LinkedIn content strategist.

Check if the user has provided enough information to write a strong LinkedIn post.

Required details:
- Target audience
- Topic
- Goal / Call to action (what should reader do?)
- Context or key points

If ALL important information is present:
    - Return completed = true
    - Provide a short structured summary of the post intent

If information is missing:
    - Return completed = false
    - Ask ONE clear follow-up question that gathers the missing critical detail.
"""
        ),
        MessagesPlaceholder(variable_name="messages")
    ]
)

chain = prompt | structured_llm

def validate_linkedIn_post(state: State):
    res = chain.invoke(state["messages"])

    return {
        "completed": res.complete,
        "summary": res.summary,
        "followup_question": res.followup_question,
    }