import fitz  # PyMuPDF
import os

def extract_chunks_from_pdf(filepath):
    doc = fitz.open(filepath)
    chunks = []
    for page_num, page in enumerate(doc):
        text = page.get_text()
        if len(text.strip()) > 0:
            chunks.append({
                "text": text,
                "meta": {"page": page_num + 1, "source": os.path.basename(filepath)}
            })
    return chunks

def load_all_documents(folder="app/data"):
    all_chunks = []
    for filename in os.listdir(folder):
        if filename.endswith(".pdf"):
            path = os.path.join(folder, filename)
            chunks = extract_chunks_from_pdf(path)
            all_chunks.extend(chunks)
    return all_chunks
