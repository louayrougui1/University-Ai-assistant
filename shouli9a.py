from app.rag.ragChain import get_student_rag_chain

rag_chain = get_student_rag_chain("student_001")

question = "let's do exercice 1 from serie 1, actually solve it and explain it"

result = rag_chain.invoke(question)

print("ANSWER:")
print(result["answer"])
print(
    "============================================================================================"
)

print("\nSOURCES:")
for doc in result["source_documents"]:
    print(doc.metadata.get("source"))
