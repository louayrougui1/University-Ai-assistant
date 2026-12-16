from pathlib import Path

from app.cli.theme import HINT_STYLE, style
from app.database.repositories.student_repository import (
    get_student_by_id,
    create_student,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
STUDENTS_DIR = PROJECT_ROOT / "data" / "students"


def get_or_create_student(student_id: str):
    student_dir = (STUDENTS_DIR / student_id).resolve()
    print(style(student_dir, *HINT_STYLE))
    if student_dir.parent != STUDENTS_DIR.resolve():
        raise ValueError("Invalid student ID.")

    student = get_student_by_id(student_id)

    if student is None:
        student = create_student(student_id)

    student_dir.mkdir(parents=True, exist_ok=True)

    return student
