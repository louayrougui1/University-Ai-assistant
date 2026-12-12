from app.ingestion.indexer import index_student_documents
from app.rag.vector_store import vector_store

indexed_count = index_student_documents("student_001")

print(f"Successfully indexed {indexed_count} chunks!")


results = vector_store.get(
    where={"student_id": "student_001"}, include=["documents", "metadatas"]
)

print(f"Total documents: {len(results['ids'])}")

for i, (doc_id, content, metadata) in enumerate(
    zip(results["ids"], results["documents"], results["metadatas"]), start=1
):
    print("Source:", metadata.get("source"))
