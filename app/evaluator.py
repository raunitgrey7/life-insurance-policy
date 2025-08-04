import requests
import time
import json
import re
import os
from dotenv import load_dotenv

load_dotenv()  # 👈 Load environment variables from .env

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama3-8b-8192"
def query_groq(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": "You are a strict insurance policy evaluator. Never include comments in JSON."},
            {"role": "user", "content": prompt}
        ]
    }

    for attempt in range(3):
        response = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload)

        if response.status_code == 200:
            content = response.json()['choices'][0]['message']['content'].strip()
            print("🧠 LLM Raw Content:\n", content)
            return content

        elif response.status_code == 429:
            try:
                wait_time = float(response.json()["error"]["message"].split("try again in ")[1].split("s")[0])
                print(f"⚠️ Rate limit hit. Retrying in {wait_time:.2f}s...")
                time.sleep(wait_time + 1)
            except:
                time.sleep(10)
        else:
            print("❌ Raw Error from Groq:", response.text)
            raise Exception(f"Groq API error: {response.status_code} - {response.text}")

    raise Exception("LLM failed after 3 retries.")

def evaluate_decision(structured, chunks):
    # Select top N relevant chunks (limit to avoid token overflow)
    selected_chunks = chunks[:2]
    relevant_texts = ""
    for c in selected_chunks:
        text = c['text'][:800].replace("\n", " ")
        relevant_texts += f"\n- Page {c['meta']['page']} from {c['meta']['source']}: {text}"

    prompt = f"""
You are an insurance claim evaluator. Review the following customer details and insurance clauses.

Customer Info:
- Age: {structured['age']}
- Gender: {structured['gender']}
- Procedure: {structured['procedure']}
- Location: {structured['location']}
- Policy Duration (in months): {structured['policy_duration_months']}

Relevant Clauses:{relevant_texts}

ONLY return a valid JSON object like this (STRICTLY no comments, no trailing commas):

{{
    "decision": "Approved" or "Rejected",
    "amount": "Rs. XXXX" or null,
    "justification": [
        {{
            "clause": "Reason or rule from clause",
            "source_document": "Document name",
            "page": "Page number or 'N/A'"
        }}
    ]
}}
"""

    try:
        raw_response = query_groq(prompt)

        # Clean parentheses-based comments (e.g., (...))
        cleaned_response = re.sub(r'\([^)]*\)', '', raw_response)

        try:
            data = json.loads(cleaned_response)
        except json.JSONDecodeError as e:
            raise Exception(f"Invalid JSON from LLM: {e}\nRaw Output: {raw_response}")

        return {
            "decision": data.get("decision", "Unknown"),
            "amount": data.get("amount"),
            "justification": data.get("justification", [])
        }

    except Exception as e:
        return {
            "decision": "Error",
            "amount": None,
            "justification": [
                {
                    "clause": f"LLM error: {e}",
                    "source_document": "Groq",
                    "page": "-"
                }
            ]
        }
