from langchain.agents import create_agent

from app.llm.model import chat_model
from app.tools.document_tools import get_student_document_tools


def get_student_agent(student_id: str):

    tools = get_student_document_tools(student_id)

    agent = create_agent(
        model=chat_model,
        tools=tools,
        system_prompt="""
        You are a university study assistant.

        Help the student with academic questions.

        Use the search_documents tool when the question requires
        information from the student's uploaded documents.

        For general questions that don't require their documents,
        answer directly.

        Never invent information from the student's documents.
        If the retrieved information doesn't answer the question,
        clearly say so.
        """,
    )

    return agent
