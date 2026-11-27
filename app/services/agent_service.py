from app.services.llm_service import get_llm_response
from app.services.vector_service import search

def run_agent(query: str):
    q = query.lower()
    result_parts = []

    if "summarize" in q:
        result_parts.append(f"Summary: {query[:120]}")

    if "ticket" in q:
        result_parts.append(f"Ticket created for: {query}")

    if any(word in q for word in ["document", "what", "explain", "policy", "report"]):
        chunks = search(query, top_k=4)
        context = "\n\n".join(chunks) if chunks else "No relevant context found."
        prompt = f"""
You are a local storage assistant.
Answer only from the context.

Context:
{context}

Question:
{query}
"""
        result_parts.append(get_llm_response(prompt))

    if not result_parts:
        return "No rule matched. Try asking about documents, summaries, or tickets."

    return "\n".join(result_parts)