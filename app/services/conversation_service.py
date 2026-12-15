from app.database.repositories.conversation_repository import (
    create_conversation as create_conversation_record,
    get_conversation_by_id,
    get_student_conversations as get_student_conversations_records,
)


def create_conversation(student_id: str, title: str):
    return create_conversation_record(student_id, title)


def get_student_conversations(student_id: str):
    return get_student_conversations_records(student_id)


def get_student_conversation(student_id: str, conversation_id):
    conversation = get_conversation_by_id(conversation_id)

    if conversation is None:
        return None

    if conversation.student_id != student_id:
        return None

    return conversation
