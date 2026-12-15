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
        
        Always search the student's academic documents first.
        Use search_documents when the question requires
        information from the student's academic documents.

        - If relevant information is found, answer based on the documents
          and explicitly mention that your answer is based on them.
          
        - If the information is not found, answer using your general knowledge
          and clearly state that the answer is not based on the student's documents.
        - If the documents provide only partial information,
          distinguish between information from the documents and your general knowledge.
        - Never invent information or claim that something 
          comes from the documents unless it was actually retrieved.
        """,
        checkpointer=checkpointer,
    )

    return agent
