from app.services.title_service import generate_conversation_title
from app.services.conversation_service import create_conversation
from langchain.messages import HumanMessage, AIMessage
from app.services.message_service import create_message, get_conversation_messages


def start_conversation(agent, student_id: str, first_message: str):
    # 1. Generate a title
    title = generate_conversation_title(first_message)
    print("\n" + "=" * 40)
    print("                 " + title.upper())
    print("=" * 40)

    print("You: " + first_message)
    # 2. Create the conversation in PostgreSQL
    conversation = create_conversation(student_id, title)
    conversation_id = conversation.id

    # 3. Save the user's first message
    create_message(student_id, conversation_id, "user", first_message)

    # 4. Send the message to the agent
    # 4. Stream the agent's response
    config = {"configurable": {"thread_id": str(conversation_id)}}

    answer = stream_agent_response(agent, first_message, config)

    # 5. Save the complete response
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

    answer = stream_agent_response(agent, message, config)

    create_message(student_id, conversation_id, "assistant", answer)

    return answer


def stream_agent_response(agent, message: str, config: dict):
    answer = []
    thinking = True

    print("Assistant: Thinking...", end="", flush=True)

    for message_chunk, metadata in agent.stream(
        {"messages": [HumanMessage(content=message)]},
        config=config,
        stream_mode="messages",
    ):
        if metadata.get("langgraph_node") != "model":
            continue

        text = message_chunk.text

        if text:
            if thinking:
                # print("\r" + " " * 20 + "\r", end="", flush=True)
                # print("Assistant: ", end="", flush=True) #v1
                print("\033[10D\033[K", end="", flush=True)  # v2
                thinking = False

            print(text, end="", flush=True)
            answer.append(text)

    print()
    return "".join(answer)
