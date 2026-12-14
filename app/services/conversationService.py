import uuid
from datetime import datetime, timezone

# Temporary storage
conversations = {}


def create_conversation(student_id: str, title: str = "New conversation"):
    conversation_id = str(uuid.uuid4())

    conversation = {
        "id": conversation_id,
        "student_id": student_id,
        "title": title,
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc),
    }

    conversations[conversation_id] = conversation

    return conversation


def get_student_conversations(student_id: str):
    return [
        conversation
        for conversation in conversations.values()
        if conversation["student_id"] == student_id
    ]


def get_conversation(conversation_id: str):
    return conversations.get(conversation_id)
