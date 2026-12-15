from app.services.student_service import get_or_create_student
from app.agent.agent import get_student_agent
from app.services.chat_service import start_conversation, continue_conversation

# 1. Get the student
student = get_or_create_student("student_001")

# 2. Create the agent
agent = get_student_agent(student.id)

# 3. Start a new conversation
first_result = start_conversation(agent, student.id, "Explain database normalization.")

conversation = first_result["conversation"]

print("\nConversation title:", conversation.title)
print("\nAssistant:", first_result["answer"])

# 4. Continue the same conversation
second_result = continue_conversation(
    agent, student.id, conversation.id, "Can you give me an example?"
)

print("\nAssistant:", second_result["answer"])
