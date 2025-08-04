# build_index.py
from app.document_loader import load_all_documents
from app.embedder import create_index

def main():
    print("📥 Loading documents...")
    chunks = load_all_documents()
    
    print(f"🧩 Loaded {len(chunks)} chunks. Creating index...")
    create_index(chunks)

    print("✅ FAISS index created and saved to app/index/faiss_index.pkl")

if __name__ == "__main__":
    main()
