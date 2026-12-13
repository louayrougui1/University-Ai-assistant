from langchain.tools import tool

from app.rag.retriever import get_student_retriever


def get_student_document_tools(student_id: str):

    retriever = get_student_retriever(student_id)

    @tool
    def search_documents(question: str) -> str:
        """
        Search the student's academic documents for information
        about their courses, notes, exams, and projects.
        Use this when the user asks about their uploaded documents.
        """

        docs = retriever.invoke(question)

        if not docs:
            return "No relevant information was found in the student's documents."

        formatted_docs = "\n\n".join(
            f"Source: {doc.metadata.get('source')}\n"
            f"Page: {doc.metadata.get('page', 'Not available')}\n"
            f"Content: {doc.page_content}"
            for doc in docs
        )

        return formatted_docs

    return [search_documents]
