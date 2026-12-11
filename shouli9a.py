from app.ingestion.loader import load_student_documents
from app.ingestion.splitter import split_documents

documents = load_student_documents("student_001")
chunks = split_documents(documents)

print(f"Original documents: {len(documents)}")
print(f"Generated chunks: {len(chunks)}")

for i, chunk in enumerate(chunks[:5]):
    print(f"\n--- CHUNK {i + 1} ---")
    print(chunk.page_content[:300])
    print(chunk.metadata)
