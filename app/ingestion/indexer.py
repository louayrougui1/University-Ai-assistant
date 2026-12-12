from app.ingestion.loader import load_student_documents
from app.ingestion.splitter import split_documents
from app.rag.vector_store import vector_store


def index_student_documents(student_id: str):
    documents = load_student_documents(student_id)
    chunks = split_documents(documents)
    chunks = chunks[: len(chunks) // 2]
    # for chunk in chunks:
    #     print("source: ", chunk.metadata["source"])
    if not chunks:
        raise ValueError("No document chunks found to index.")

    # Replace this student's previous indexed documents
    vector_store.delete(where={"student_id": student_id})

    # Chroma generates embeddings and stores the chunks
    ids = vector_store.add_documents(chunks)

    return len(ids)
