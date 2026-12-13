from app.rag.vector_store import vector_store


def get_student_retriever(student_id: str):
    search_options = {
        "k": 10,
        "filter": {
            "student_id": student_id,
        },
    }
    return vector_store.as_retriever(
        search_type="similarity", search_kwargs=search_options
    )
