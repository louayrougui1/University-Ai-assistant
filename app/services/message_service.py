from app.database.repositories.message_repository import (
    create_message as create_message_record,
    get_conversation_messages as get_messages_records,
    get_latest_messages as get_latest_messages_records,
)

from app.services.conversation_service import get_student_conversation


def create_message(student_id: str, conversation_id, role: str, content: str):
    conversation = get_student_conversation(student_id, conversation_id)

    if conversation is None:
        return None

    return create_message_record(conversation_id, role, content)


def get_conversation_messages(student_id: str, conversation_id):
    conversation = get_student_conversation(student_id, conversation_id)

    if conversation is None:
        return None

    return get_messages_records(conversation_id)


def get_latest_messages(student_id: str, conversation_id, limit: int = 4):
    conversation = get_student_conversation(student_id, conversation_id)

    if conversation is None:
        return None

    return get_latest_messages_records(conversation_id, limit)
