from app.services.chatService import start_conversation

result = start_conversation(
    student_id="student_001",
    first_message="Explain message brokers and give me a RabbitMQ example.",
)

print("TITLE:", result["conversation"]["title"])
print("CONVERSATION ID:", result["conversation"]["id"])
print("\nANSWER:")
print(result["answer"])
