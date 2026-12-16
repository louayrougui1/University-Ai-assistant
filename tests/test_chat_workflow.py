from app.services.student_service import get_or_create_student
from app.agent.agent import get_student_agent
from app.services.chat_service import (
    start_conversation,
    continue_conversation,
    send_message,
)
from app.services.message_service import get_conversation_messages
from app.cli.theme import (
    ASSISTANT_STYLE,
    INFO_STYLE,
    TITLE_STYLE,
    USER_STYLE,
    style,
)

student = get_or_create_student("student_003")

# First agent instance (fresh InMemorySaver)
agent = get_student_agent(student.id)

# 1. Start a new conversation
first_result = start_conversation(agent, student.id, "Explain database normalization.")

conversation = first_result["conversation"]

print("\n" + style("Title: ", *TITLE_STYLE) + conversation.title)
print("\n" + style("Assistant: ", *ASSISTANT_STYLE) + first_result["answer"])

# 2. Send another message in the same conversation
answer = send_message(agent, student.id, conversation.id, "Give me an example.")

print("\n" + style("Assistant: ", *ASSISTANT_STYLE) + answer)

# 3. Simulate reopening the application:
# Create a new agent with an empty InMemorySaver.
new_agent = get_student_agent(student.id)

config = continue_conversation(new_agent, student.id, conversation.id)

print(style("\nConversation restored!", *INFO_STYLE))

# 4. Send another message after restoration
answer = send_message(
    new_agent,
    student.id,
    conversation.id,
    "Now explain the difference between 1NF and 2NF.",
)

print("\n" + style("Assistant: ", *ASSISTANT_STYLE) + answer)

# 5. Inspect PostgreSQL history
messages = get_conversation_messages(student.id, conversation.id)

print(style("\n--- Stored conversation history ---", *INFO_STYLE))

for message in messages:
    role_style = USER_STYLE if message.role == "user" else ASSISTANT_STYLE
    print(style(f"{message.role}: ", *role_style) + message.content[0:30])
