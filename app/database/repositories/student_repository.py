from app.database.connection import SessionLocal
from app.database.models import Student


def get_student_by_id(student_id: str):
    with SessionLocal() as session:
        student = session.get(Student, student_id)
        return student


def create_student(student_id: str):
    with SessionLocal() as session:
        student = Student(id=student_id)

        session.add(student)
        session.commit()
        session.refresh(student)

        return student
