from app.agent.agent import get_student_agent
from app.services.conversationService import create_conversation
from app.services.titleService import generate_conversation_title


def start_conversation(student_id: str, first_message: str):

    # 1. Generate a title from the first message
    title = generate_conversation_title(first_message)

    # 2. Create the conversation
    conversation = create_conversation(student_id, title)

    # 3. Get the conversation ID
    conversation_id = conversation["id"]

    # 4. Create the agent
    agent = get_student_agent(student_id)

    # 5. Configure the conversation thread
    config = {"configurable": {"thread_id": conversation_id}}

    # 6. Send the original message to the agent
    result = agent.invoke(
        {"messages": [{"role": "user", "content": first_message}]}, config=config
    )

    return {"conversation": conversation, "answer": result["messages"][-1].content}
