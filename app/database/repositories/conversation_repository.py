from sqlalchemy import select

from app.database.connection import SessionLocal
from app.database.models import Conversation


def create_conversation(student_id: str, title: str):
    with SessionLocal() as session:
        conversation = Conversation(student_id=student_id, title=title)

        session.add(conversation)
        session.commit()
        session.refresh(conversation)

        return conversation


def get_conversation_by_id(conversation_id):
    with SessionLocal() as session:
        return session.get(Conversation, conversation_id)


def get_student_conversations(student_id: str):
    with SessionLocal() as session:
        statement = (
            select(Conversation)
            .where(Conversation.student_id == student_id)
            .order_by(Conversation.updated_at.desc())
        )

        return session.scalars(statement).all()
