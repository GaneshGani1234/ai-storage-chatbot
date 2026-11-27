from fastapi import APIRouter
from app.services.agent_service import run_agent

router = APIRouter()

@router.get("/agent")
def agent(q: str):
    return {"response": run_agent(q)}