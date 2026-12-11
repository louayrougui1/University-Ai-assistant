from app.ingestion.indexer import index_student_documents

count = index_student_documents("student_001")

print(f"Successfully indexed {count} chunks!")
