from app.services.message_service import get_latest_messages
from app.services.chat_service import continue_conversation, send_message
from app.services.conversation_service import get_student_conversation
from app.cli.theme import (
    ASSISTANT_STYLE,
    ERROR_STYLE,
    HINT_STYLE,
    USER_STYLE,
    header,
    prompt,
    style,
)


def show_chat(agent, student_id: str, conversation_id, showHistory=True):
    # Restore conversation into the agent's checkpointer
    config = continue_conversation(agent, student_id, conversation_id)
    conversation = get_student_conversation(student_id, conversation_id)
    if config is None:
        print(style("Conversation not found.", *ERROR_STYLE))
        return
    if showHistory:
        print(header(conversation.title.upper()))
        # Display the latest four messages
        messages = get_latest_messages(student_id, conversation_id)

        for message in messages:
            if message.role == "user":
                print("\n" + style("You: ", *USER_STYLE) + message.content)
            else:
                print("\n" + style("Assistant: ", *ASSISTANT_STYLE) + message.content)

    print("\n" + style("Type /back to return or /exit to quit.", *HINT_STYLE))

    while True:
        user_input = input(prompt("\nYou: ", *USER_STYLE)).strip()

        if not user_input:
            continue

        if user_input == "/back":
            return

        if user_input == "/exit":
            raise SystemExit

        send_message(agent, student_id, conversation_id, user_input)
