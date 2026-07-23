import requests
import json
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"


def _call_ollama(prompt: str) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
    }
    response = requests.post(OLLAMA_URL, json=payload, timeout=60)
    response.raise_for_status()
    data = response.json()
    return data.get("response", "").strip()


def _extract_sql(raw_text: str) -> str:
    fence_match = re.search(
        r"```(?:sql)?\s*(.*?)```",
        raw_text,
        re.DOTALL | re.IGNORECASE,
    )
    if fence_match:
        return fence_match.group(1).strip()

    return raw_text.strip()


def generate_sql(question: str, schema_text: str) -> str:
    prompt = f"""You are a SQL expert. Given the database schema below, write a single
valid SQLite SELECT query that answers the user's question.

Database schema:
{schema_text}

Rules:
- Only use tables and columns that exist in the schema above.
- Only generate SELECT queries. Never generate INSERT, UPDATE, DELETE, or DROP.
- Return ONLY the SQL query, wrapped in a ```sql code block. No explanation.

Question: {question}

SQL query:"""

    raw_response = _call_ollama(prompt)
    sql_query = _extract_sql(raw_response)
    return sql_query


def explain_sql(sql_query: str) -> str:
    prompt = f"""Explain in simple, plain English what the following SQL query does.
Keep the explanation to 2-3 sentences, written for a non-technical person.

SQL query:
{sql_query}

Explanation:"""

    return _call_ollama(prompt)