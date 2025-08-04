from app.embedder import search_index

def build_query(structured):
    return f"{structured['procedure']} in {structured['location']} with policy age {structured['policy_duration_months']} months"

def retrieve_relevant_chunks(structured):
    query_text = build_query(structured)
    return search_index(query_text)
