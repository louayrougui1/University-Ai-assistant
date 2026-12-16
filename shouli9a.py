from app.agent.agent import get_student_agent
from app.services.student_service import get_or_create_student
from app.services.conversation_service import get_student_conversations
from app.cli.chat import show_chat
from app.cli.dashboard import show_dashboard
from app.cli.theme import ACCENT_STYLE, prompt

student = get_or_create_student("student_001")
agent = get_student_agent(student.id)

conversations = show_dashboard(student.id)


choice = int(input(prompt("\nChoose a conversation: ", *ACCENT_STYLE)))

show_chat(agent, student.id, conversations[choice - 1].id)
