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

from app.tools.document_tools import get_student_document_tools

tools = get_student_document_tools("student_001")

search_tool = tools[0]

result = search_tool.invoke({"question": "Tell me about message rabbitmq"})

print(result)
