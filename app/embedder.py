from sentence_transformers import SentenceTransformer
import faiss
import pickle
import os

model = SentenceTransformer('all-MiniLM-L6-v2')
index_file = "app/index/faiss_index.pkl"

def create_index(chunks):
    texts = [chunk['text'] for chunk in chunks]
    embeddings = model.encode(texts)
    
    index = faiss.IndexFlatL2(embeddings[0].shape[0])
    index.add(embeddings)

    with open(index_file, "wb") as f:
        pickle.dump((index, chunks), f)

def search_index(query_text, top_k=5):
    if not os.path.exists(index_file):
        raise RuntimeError("Index not found. Run embedder.create_index first.")

    with open(index_file, "rb") as f:
        index, chunks = pickle.load(f)

    query_embedding = model.encode([query_text])
    distances, indices = index.search(query_embedding, top_k)

    return [chunks[i] for i in indices[0]]
