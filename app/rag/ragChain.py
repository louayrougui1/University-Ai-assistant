from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableParallel

from app.llm.model import chat_model
from app.rag.retriever import get_student_retriever


def format_docs(docs):
    return "\n\n".join(
        f"Source: {doc.metadata.get('source')}\n{doc.page_content}" for doc in docs
    )


prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a university study assistant.

Answer the student's question using ONLY the provided context.
If the context does not contain the answer, say that you
couldn't find the information in their documents.

Context:
{context}""",
        ),
        ("human", "{question}"),
    ]
)


def get_student_rag_chain(student_id: str):
    retriever = get_student_retriever(student_id)
    parallel_chain = RunnableParallel(context=retriever, question=RunnablePassthrough())


from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableParallel

from app.llm.model import chat_model
from app.rag.retriever import get_student_retriever


def format_docs(docs):
    return "\n\n".join(
        f"Source: {doc.metadata.get('source')}\n"
        f"Page: {doc.metadata.get('page', 'Not available')}\n"
        f"Content: {doc.page_content}"
        for doc in docs
    )


prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a university study assistant.

Answer using the provided context.
Use it to answer the human question
If the context does not provide resource for what the human is asking, say so.

Context:
{context}""",
        ),
        ("human", "{question}"),
    ]
)


def get_student_rag_chain(student_id: str):
    retriever = get_student_retriever(student_id)

    parallel_chain = RunnableParallel(context=retriever, question=RunnablePassthrough())

    rag_chain = parallel_chain | {
        "answer": (
            RunnablePassthrough.assign(context=lambda x: format_docs(x["context"]))
            | prompt
            | chat_model
            | StrOutputParser()
        ),
        "source_documents": lambda x: x["context"],
    }

    return rag_chain
