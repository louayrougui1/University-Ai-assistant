from app.llm.model import chat_model


def generate_conversation_title(first_message: str) -> str:
    prompt = f"""
    Generate a short, descriptive title for this conversation.

    Rules:
    - Maximum 5 words.
    - No quotation marks.
    - Return only the title.

    First message:
    {first_message}
    """

    response = chat_model.invoke(prompt)

    return response.content[0]["text"].strip()
