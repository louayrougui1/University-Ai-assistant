from app.services.title_service import generate_conversation_title
from app.services.conversation_service import create_conversation
from langchain.messages import HumanMessage, AIMessage
from app.services.message_service import create_message, get_conversation_messages


def start_conversation(agent, student_id: str, first_message: str):
    # 1. Generate a title
    title = generate_conversation_title(first_message)

    # 2. Create the conversation in PostgreSQL
    conversation = create_conversation(student_id, title)
    conversation_id = conversation.id

    # 3. Save the user's first message
    create_message(student_id, conversation_id, "user", first_message)

    # 4. Send the message to the agent
    config = {"configurable": {"thread_id": str(conversation_id)}}

    result = agent.invoke(
        {"messages": [{"role": "user", "content": first_message}]}, config=config
    )

    # 5. Extract and save the assistant's response
    answer = result["messages"][-1].text

    create_message(student_id, conversation_id, "assistant", answer)

    return {"conversation": conversation, "answer": answer}


def load_conversation_history(student_id: str, conversation_id):
    stored_messages = get_conversation_messages(student_id, conversation_id)

    if stored_messages is None:
        return None

    history = []

    for message in stored_messages:
        if message.role == "user":
            history.append(HumanMessage(content=message.content))

        elif message.role == "assistant":
            history.append(AIMessage(content=message.content))

    return history


def continue_conversation(
    agent, student_id, conversation_id
):  # put the agent in conversation state
    history = load_conversation_history(student_id, conversation_id)

    if history is None:
        return None

    config = {"configurable": {"thread_id": str(conversation_id)}}

    # Check whether this conversation already exists in memory.
    state = agent.get_state(config)

    # Restore PostgreSQL history only if the checkpointer is empty.
    if not state.values.get("messages"):
        agent.update_state(config, {"messages": history})
    return config


def send_message(agent, student_id, conversation_id, message):
    config = {"configurable": {"thread_id": str(conversation_id)}}

    create_message(student_id, conversation_id, "user", message)

    result = agent.invoke({"messages": [HumanMessage(content=message)]}, config=config)

    answer = result["messages"][-1].text

    create_message(student_id, conversation_id, "assistant", answer)

    return answer
