from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle

print("Loading embedding model...")

# Same model used during embedding
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Loading vector database...")

# Load FAISS index
index = faiss.read_index("vectorstore/books.index")

print("Loading chunks...")

# Load saved chunks
with open("vectorstore/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)


def retrieve(query, top_k=3):

    print(f"\nSearching for: {query}")

    # Convert user question into vector
    query_embedding = model.encode([query])

    # Search vector database
    distances, indices = index.search(
        np.array(query_embedding),
        top_k
    )

    results = []

    for i in indices[0]:
        results.append(chunks[i])

    return results


if __name__ == "__main__":

    question = input("Ask a question: ")

    results = retrieve(question)

    print("\nTop Results:\n")

    for r in results:
        print(r)
        print("=" * 50)