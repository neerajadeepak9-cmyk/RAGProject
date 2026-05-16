from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle

from chunker import load_books, create_chunks

print("Loading embedding model...")

# AI model that converts text -> vectors
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Loading books...")

books = load_books()

print("Creating chunks...")

chunks = create_chunks(books)

print("Generating embeddings...")

# Convert text chunks into vectors
embeddings = model.encode(chunks)

print("Creating FAISS index...")

# Number of dimensions in vectors
dimension = embeddings.shape[1]

# Create vector database
index = faiss.IndexFlatL2(dimension)

# Add vectors into database
index.add(np.array(embeddings))

print("Saving vector database...")

# Save FAISS index
faiss.write_index(index, "vectorstore/books.index")

# Save chunks separately
with open("vectorstore/chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print("Vector database created successfully!")