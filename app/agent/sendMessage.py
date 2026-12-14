from app.agent.agent import get_student_agent


def send_message(agent, message, thread_id):

    return agent.invoke(
        {"messages": [{"role": "user", "content": message}]},
        config={"configurable": {"thread_id": thread_id}},
    )
