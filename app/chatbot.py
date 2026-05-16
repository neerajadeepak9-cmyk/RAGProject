import requests
from rag_pipeline import retrieve

OLLAMA_URL = "http://localhost:11434/api/generate"

def ask_llm(prompt):

    response = requests.post(OLLAMA_URL, json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })

    return response.json()["response"]


def ask(question):

    # Step 1: retrieve relevant context
    context_chunks = retrieve(question)

    context = "\n\n".join(context_chunks)

    # Step 2: build prompt
    prompt = f"""
You are a helpful assistant answering questions using book data.

Use ONLY the context below.

Context:
{context}

Question:
{question}

Answer in a simple and clear way.
"""

    # Step 3: get AI response
    answer = ask_llm(prompt)

    return answer


if __name__ == "__main__":

    print("RAG Chatbot Ready (Ollama + FAISS)\n")

    while True:
        q = input("Ask: ")

        if q.lower() in ["exit", "quit"]:
            break

        print("\nThinking...\n")

        print(ask(q))
        print("\n" + "-"*50)