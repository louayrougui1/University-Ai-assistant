from app.ingestion.loader import load_student_documents
from app.ingestion.splitter import split_documents
from app.rag.vector_store import vector_store
from app.cli.theme import ACCENT_STYLE, INFO_STYLE, SUCCESS_STYLE, style
import time
from pathlib import Path


def index_student_documents(student_id: str):
    documents = load_student_documents(student_id)
    chunks = split_documents(documents)
    student_dir = Path("data/students") / student_id
    print(style(f"Indexing documents in: {student_dir}", *INFO_STYLE))
    if not chunks:
        raise ValueError("No document chunks found to index.")

    # Replace this student's previous indexed documents
    vector_store.delete(where={"student_id": student_id})

    batches = [chunks[i : i + 15] for i in range(0, len(chunks), 15)]

    print(style("Indexing in progress...", *INFO_STYLE))

    indexed_ids = []

    try:
        for i, batch in enumerate(batches, start=1):
            indexed_ids.extend(vector_store.add_documents(batch))

            progress = int(i / len(batches) * 100)

            print(
                style(f"\rIndexing progress: {progress}%", *ACCENT_STYLE),
                end="",
                flush=True,
            )

            if i < len(batches):
                time.sleep(10)

    except Exception as error:
        raise RuntimeError(
            "Google embedding service failed. Please try indexing again."
        ) from error

    print(style("\nIndexing completed successfully!", *SUCCESS_STYLE))

    return len(indexed_ids)
