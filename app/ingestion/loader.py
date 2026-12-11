from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader,
)

SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt",
    ".md",
}


def get_loader(file_path: Path):
    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return PyPDFLoader(str(file_path))

    if extension == ".docx":
        return Docx2txtLoader(str(file_path))

    if extension in {".txt", ".md"}:
        return TextLoader(str(file_path), encoding="utf-8")

    return None


def load_student_documents(student_id: str):
    student_dir = Path("data/students") / student_id
    print(student_dir)
    if not student_dir.exists():
        raise FileNotFoundError(f"No documents folder found for {student_id}")

    documents = []

    for file_path in student_dir.rglob("*"):
        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        loader = get_loader(file_path)

        if loader is None:
            continue

        loaded_docs = loader.load()

        for doc in loaded_docs:
            doc.metadata["student_id"] = student_id
            doc.metadata["source"] = str(file_path.relative_to(student_dir))

            relative_parent = file_path.parent.relative_to(student_dir)
            doc.metadata["category"] = (
                relative_parent.parts[0] if relative_parent.parts else "general"
            )

        documents.extend(loaded_docs)

    return documents
