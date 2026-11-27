from fastapi import APIRouter
from app.services.vector_service import search
from app.services.llm_service import get_llm_response

router = APIRouter()

@router.get("/chat")
def chat(q: str):
    results = search(q, top_k=4)

    if not results:
        return {"answer": "No data found"}

    context = "\n".join(results)

    prompt = f"""
You are a data analyst.

Answer ONLY from the data below.
Do not guess.

Data:
{context}

Question:
{q}
"""

    answer = get_llm_response(prompt)
    return {"answer": answer}