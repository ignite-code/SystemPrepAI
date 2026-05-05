from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict
import json
from datetime import datetime
from ai_engine import SystemDesignInterviewer
import uvicorn

app = FastAPI(title="AI System Design Interview Simulator API")

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global interviewer instance
interviewer = SystemDesignInterviewer()
sessions = {}  # Store session data

# Pydantic models
class QuestionRequest(BaseModel):
    difficulty: str = "intermediate"
    domain: str = "general"

class EvaluationRequest(BaseModel):
    question: str
    response: str
    diagram_description: str = ""

class FollowUpRequest(BaseModel):
    question: str
    response: str
    diagram_description: str = ""

class SessionSaveRequest(BaseModel):
    session_data: Dict

class SessionResponse(BaseModel):
    session_id: str
    timestamp: str
    question: str
    response: str
    evaluation: Optional[str] = ""
    follow_ups: Optional[str] = ""
    diagram_description: Optional[str] = ""

@app.get("/")
async def root():
    return {"message": "AI System Design Interview Simulator API"}

@app.get("/api/status")
async def get_status():
    """Get Ollama connection status"""
    status = interviewer.check_ollama_status()
    return status

@app.post("/api/test-ai")
async def test_ai():
    """Test AI response capability"""
    try:
        test_result = interviewer.client.generate("Say 'AI is working!' in one sentence.", timeout=30)
        if test_result and not test_result.startswith("Error"):
            return {"status": "success", "response": test_result}
        else:
            return {"status": "error", "response": test_result}
    except Exception as e:
        return {"status": "error", "response": str(e)}

@app.post("/api/generate-question")
async def generate_question(request: QuestionRequest):
    """Generate a new interview question"""
    try:
        question = interviewer.generate_interview_question(request.difficulty, request.domain)
        return {"question": question}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/evaluate")
async def evaluate_response(request: EvaluationRequest):
    """Evaluate a design response"""
    try:
        evaluation = interviewer.evaluate_design_response(
            request.question, 
            request.response, 
            request.diagram_description
        )
        return {"evaluation": evaluation}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/follow-up")
async def generate_follow_up(request: FollowUpRequest):
    """Generate follow-up questions"""
    try:
        follow_ups = interviewer.generate_follow_up(
            request.question, 
            request.response, 
            request.diagram_description
        )
        return {"follow_ups": follow_ups}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/sessions")
async def save_session(request: SessionSaveRequest):
    """Save interview session"""
    try:
        session_id = f"session_{len(sessions) + 1}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        session_data = request.session_data
        session_data["session_id"] = session_id
        session_data["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        sessions[session_id] = session_data
        return {"session_id": session_id, "message": "Session saved successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/sessions")
async def get_sessions():
    """Get all saved sessions"""
    return {"sessions": list(sessions.values())}

@app.delete("/api/sessions/{session_id}")
async def delete_session(session_id: str):
    """Delete a specific session"""
    if session_id in sessions:
        del sessions[session_id]
        return {"message": "Session deleted successfully"}
    else:
        raise HTTPException(status_code=404, detail="Session not found")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)