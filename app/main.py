# import logging
import warnings

warnings.filterwarnings("ignore")
# logging.disable(logging.WARNING)

from app.agent.agent import get_student_agent
from app.services.student_service import get_or_create_student
from app.services.chat_service import start_conversation
from app.cli.dashboard import show_dashboard
from app.cli.chat import show_chat
from app.ingestion.indexer import index_student_documents
from app.cli.theme import (
    ACCENT_STYLE,
    ERROR_STYLE,
    HINT_STYLE,
    INFO_STYLE,
    header,
    prompt,
    style,
)


def main():
    print(header("UNIVERSITY AI ASSISTANT"))
    print(style("Type /exit at any time to quit.", *HINT_STYLE))

    while True:
        # 1. Student selection
        student_id = input(prompt("\nEnter student ID: ", *ACCENT_STYLE)).strip()

        if student_id == "/exit":
            break

        if student_id == "/back":
            print(style("You are already at student selection.", *INFO_STYLE))
            continue

        if not student_id:
            continue

        try:
            student = get_or_create_student(student_id)
        except Exception as error:
            print(style(f"\nDatabase error: {error}", *ERROR_STYLE))
            continue
        agent = get_student_agent(student.id)

        # 2. Student dashboard
        while True:
            conversations = show_dashboard(student.id)
            choice = input(prompt("\nYour choice: ", *ACCENT_STYLE)).strip()

            if choice == "/exit":
                return

            if choice == "/back":
                break
            if choice == "/index":
                try:
                    count = index_student_documents(student.id)
                except Exception as error:
                    print(style(f"\nIndexing failed: {error}", *ERROR_STYLE))
                continue

            # 3. Create a new conversation
            if choice == "0":
                print(style("/back to cancel | /exit to quit", *HINT_STYLE))

                first_message = input(
                    prompt("\nType your first message : ", *ACCENT_STYLE)
                ).strip()

                if first_message == "/exit":
                    return

                if first_message == "/back":
                    continue

                if not first_message:
                    continue

                result = start_conversation(agent, student.id, first_message)

                conversation = result["conversation"]

                show_chat(agent, student.id, conversation.id, showHistory=False)

            # 4. Open an existing conversation
            elif choice.isdigit():
                index = int(choice)

                if 1 <= index <= len(conversations):
                    conversation = conversations[index - 1]

                    show_chat(agent, student.id, conversation.id)
                else:
                    print(style("Invalid selection.", *ERROR_STYLE))

            else:
                print(style("Invalid selection.", *ERROR_STYLE))


if __name__ == "__main__":
    main()
