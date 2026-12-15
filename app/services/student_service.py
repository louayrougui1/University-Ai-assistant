from app.database.repositories.student_repository import (
    get_student_by_id,
    create_student,
)


def get_or_create_student(student_id: str):
    student = get_student_by_id(student_id)

    if student is not None:
        return student

    return create_student(student_id)
