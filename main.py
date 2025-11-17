from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

# --- Models ---
class DiagnosticRequest(BaseModel):
    user_id: str
    message: str

class DiagnosticResponse(BaseModel):
    status: str
    timestamp: str
    analysis: str

# --- Root route ---
@app.get("/")
def home():
    return {"message": "VV-APP backend is running"}

# --- Diagnostic logic ---
@app.post("/diagnostic", response_model=DiagnosticResponse)
def run_diagnostic(req: DiagnosticRequest):
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    # Simple mock diagnostic logic for now
    analysis_output = f"Received message for analysis: {req.message}"

    return DiagnosticResponse(
        status="OK",
        timestamp=str(datetime.utcnow()),
        analysis=analysis_output
    )

# --- User route example ---
@app.get("/user/{user_id}")
def get_user(user_id: str):
    return {"user_id": user_id, "status": "User fetch is working"}
