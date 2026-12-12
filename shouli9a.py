from app.rag.ragChain import get_student_rag_chain

rag_chain = get_student_rag_chain("student_001")

question = "Tell me about message brokers"

answer = rag_chain.invoke(question)

print(answer)
