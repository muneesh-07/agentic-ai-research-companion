from fastapi import FastAPI
from uuid import uuid4

app = FastAPI(
    title="Agentic AI Research Companion",
    version="1.0.0"
)


# -----------------------------
# HEALTH CHECK
# -----------------------------
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "agentic-ai-research-companion",
        "version": "1.0.0"
    }


# -----------------------------
# START RESEARCH SESSION
# -----------------------------
@app.post("/research")
def start_research():
    session_id = str(uuid4())

    return {
        "session_id": session_id,
        "status": "started",
        "message": "Research workflow initiated",
        "data": {
            "topic": "Agentic AI Systems",
            "iteration": 1,
            "quality_score": 0.0
        }
    }


# -----------------------------
# FETCH SESSION DETAILS
# -----------------------------
@app.get("/sessions/{session_id}")
def get_session(session_id: str):
    return {
        "session_id": session_id,
        "status": "running",
        "topic": "Agentic AI Systems",
        "research_output": "Mock research output...",
        "critique": "Mock critique...",
        "gaps": [
            "Missing benchmarks",
            "Missing ethical analysis",
            "Missing case studies"
        ],
        "iteration": 2,
        "quality_score": 7.8
    }