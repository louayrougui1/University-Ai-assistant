from app.services.conversation_service import get_student_conversations
from app.cli.theme import HINT_STYLE, OPTION_STYLE, header, style


def show_dashboard(student_id: str):
    conversations = get_student_conversations(student_id)

    print(header("STUDENT DASHBOARD"))

    print("\n" + style("[0]", *OPTION_STYLE) + " New conversation")

    for index, conversation in enumerate(conversations, start=1):
        print(style(f"[{index}]", *OPTION_STYLE) + f" {conversation.title}")

    print("\nEnter a number to select an option.")
    print(style("Type /back to return.", *HINT_STYLE))
    print(style("Type /exit to quit.", *HINT_STYLE))

    return conversations
