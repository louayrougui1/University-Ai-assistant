from app.services.conversation_service import get_student_conversations


def show_dashboard(student_id: str):
    conversations = get_student_conversations(student_id)

    print("\n" + "=" * 40)
    print("       STUDENT DASHBOARD")
    print("=" * 40)

    print("\n[0] New conversation")

    for index, conversation in enumerate(conversations, start=1):
        print(f"[{index}] {conversation.title}")

    print("\nEnter a number to select an option.")
    print("Type /back to return.")
    print("Type /exit to quit.")

    return conversations
