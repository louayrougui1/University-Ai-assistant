from app.services.conversationService import create_conversation
from app.services.titleService import generate_conversation_title


def start_conversation(agent, student_id: str, first_message: str):

    title = generate_conversation_title(first_message)

    conversation = create_conversation(student_id, title)

    conversation_id = conversation["id"]

    config = {"configurable": {"thread_id": conversation_id}}

    result = agent.invoke(
        {"messages": [{"role": "user", "content": first_message}]}, config=config
    )

    return {"conversation": conversation, "answer": result["messages"][-1].content}
