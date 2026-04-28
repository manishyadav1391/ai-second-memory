from langchain_ollama import OllamaLLM

def ask_question(db, query):
    docs = db.similarity_search(query, k=4)

    context = "\n".join([doc.page_content for doc in docs])

    llm = OllamaLLM(model="mistral:latest")   # 👈 exact name from ollama list

    prompt = f"""
    Answer the question using ONLY the context below.

    If the answer is not in the context, say "I don't know".

    Context:
    {context}

    Question:
    {query}
    """

    response = llm.invoke(prompt)

    return response