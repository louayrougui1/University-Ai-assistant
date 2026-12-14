from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from app.llm.model import chat_model
from app.tools.document_tools import get_student_document_tools


def get_student_agent(student_id: str):

    tools = get_student_document_tools(student_id)

    checkpointer = InMemorySaver()

    agent = create_agent(
        model=chat_model,
        tools=tools,
        system_prompt="""
        You are a university study assistant.

        Use search_documents when the question requires
        information from the student's academic documents.

        For general questions, answer directly.
        Never invent information from the student's documents.
        """,
        checkpointer=checkpointer,
    )

    return agent
