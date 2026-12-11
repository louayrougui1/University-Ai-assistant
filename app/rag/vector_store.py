from langchain_chroma import Chroma

from app.llm.embeddings import embeddings

vector_store = Chroma(
    collection_name="student_documents",
    embedding_function=embeddings,
    persist_directory="./chroma_db",
)
