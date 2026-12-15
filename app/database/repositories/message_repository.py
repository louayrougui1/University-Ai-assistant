from sqlalchemy import select

from app.database.connection import SessionLocal
from app.database.models import Message
from sqlalchemy import select, update, func

from app.database.models import Message, Conversation


def create_message(conversation_id, role: str, content: str):
    with SessionLocal() as session:
        message = Message(conversation_id=conversation_id, role=role, content=content)

        session.add(message)

        session.execute(
            update(Conversation)
            .where(Conversation.id == conversation_id)
            .values(updated_at=func.now())
        )

        session.commit()
        session.refresh(message)

        return message


def get_conversation_messages(conversation_id):
    with SessionLocal() as session:
        statement = (
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at.asc())
        )

        return session.scalars(statement).all()


def get_latest_messages(conversation_id, limit: int = 4):
    with SessionLocal() as session:
        statement = (
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at.desc())
            .limit(limit)
        )

        messages = session.scalars(statement).all()

        return list(reversed(messages))
