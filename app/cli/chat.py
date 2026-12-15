from app.services.message_service import get_latest_messages
from app.services.chat_service import continue_conversation, send_message


def show_chat(agent, student_id: str, conversation_id):
    # Restore conversation into the agent's checkpointer
    config = continue_conversation(agent, student_id, conversation_id)

    if config is None:
        print("Conversation not found.")
        return

    print("\n" + "=" * 40)
    print("             CHAT")
    print("=" * 40)

    # Display the latest four messages
    messages = get_latest_messages(student_id, conversation_id)

    for message in messages:
        if message.role == "user":
            print(f"\nYou: {message.content}")
        else:
            print(f"\nAssistant: {message.content}")

    print("\nType /back to return or /exit to quit.")

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input == "/back":
            return

        if user_input == "/exit":
            raise SystemExit

        answer = send_message(agent, student_id, conversation_id, user_input)

        print(f"\nAssistant: {answer}")
