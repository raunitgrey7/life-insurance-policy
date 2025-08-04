from app.query_parser import parse_query
from app.document_loader import load_all_documents
from app.embedder import create_index
from app.retriever import retrieve_relevant_chunks
from app.evaluator import evaluate_decision

def process_query_pipeline(query: str):
    structured = parse_query(query)
    documents = load_all_documents()
    create_index(documents)  # Create vector index if not already
    relevant_chunks = retrieve_relevant_chunks(structured)
    result = evaluate_decision(structured, relevant_chunks)
    return result
