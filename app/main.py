from app.agent.agent import get_student_agent
from app.services.student_service import get_or_create_student
from app.services.chat_service import start_conversation
from app.cli.dashboard import show_dashboard
from app.cli.chat import show_chat


def main():

    while True:
        # 1. Student selection
        student_id = input("\nEnter student ID: ").strip()

        if student_id == "/exit":
            break

        if student_id == "/back":
            print("You are already at student selection.")
            continue

        if not student_id:
            continue

        student = get_or_create_student(student_id)
        agent = get_student_agent(student.id)

        # 2. Student dashboard
        while True:
            conversations = show_dashboard(student.id)

            choice = input("\nYour choice: ").strip()

            if choice == "/exit":
                return

            if choice == "/back":
                break

            # 3. Create a new conversation
            if choice == "0":
                first_message = input("\nType your first message: ").strip()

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
                    print("Invalid selection.")

            else:
                print("Invalid selection.")


if __name__ == "__main__":
    main()
