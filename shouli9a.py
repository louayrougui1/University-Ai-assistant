# from app.rag.ragChain import get_student_rag_chain

# rag_chain = get_student_rag_chain("student_001")

# question = "let's do exercice 1 from serie 1, actually solve it and explain it"

# result = rag_chain.invoke(question)

# print("ANSWER:")
# print(result["answer"])
# print(
#     "============================================================================================"
# )

# print("\nSOURCES:")
# for doc in result["source_documents"]:
#     print(doc.metadata.get("source"))
from app.agent.agent import get_student_agent

agent = get_student_agent("student_001")

result = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "Explain message brokers from my course notes."}
        ]
    }
)

for message in result["messages"]:

    print("\nMessage type:", type(message).__name__)

    # Did the AI request a tool?
    if getattr(message, "tool_calls", None):
        print("TOOL CALLED:")
        for tool_call in message.tool_calls:
            print("Tool name:", tool_call["name"])
            print("Arguments:", tool_call["args"])

    # Is this a tool's response?
    if getattr(message, "name", None):
        print("TOOL RESULT FROM:", message.name)
        print("Result: \n", message.content)

print("======================================================================")

print(result["messages"][-1].content[0]["text"])
# from app.tools.document_tools import get_student_document_tools

# tools = get_student_document_tools("student_001")

# search_tool = tools[0]

# result = search_tool.invoke({"question": "Tell me about message rabbitmq"})

# print(result)
