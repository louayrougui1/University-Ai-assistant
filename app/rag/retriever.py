from app.rag.vector_store import vector_store


def get_student_retriever(student_id: str):
    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 20, "filter": {"student_id": student_id}},
    )
