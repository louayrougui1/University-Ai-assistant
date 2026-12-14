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
# from app.tools.document_tools import get_student_document_tools
from app.agent.agent import get_student_agent

agent = get_student_agent("student_001")

config = {"configurable": {"thread_id": "test_conversation_001"}}

# First message
result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "Explain message brokers. brieflyyy in one sentence",
            }
        ]
    },
    config=config,
)

print("FIRST RESPONSE:")
print(result["messages"][-1].content)


# Second message, same conversation
result = agent.invoke(
    {"messages": [{"role": "user", "content": "Give me a RabbitMQ example."}]},
    config=config,
)

print("\nSECOND RESPONSE:")
print(result["messages"][-1].content)
result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "did you answer using the context returned with rag ?",
            }
        ]
    },
    config=config,
)

print("\nSECOND RESPONSE:")
print(result["messages"][-1].content)
# tools = get_student_document_tools("student_001")

# search_tool = tools[0]

# result = search_tool.invoke({"question": "Tell me about message rabbitmq"})

# print(result)
