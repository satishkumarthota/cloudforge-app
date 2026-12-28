from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="CloudForge Enrollment Service")

class EnrollmentRequest(BaseModel):
    user_id: str
    plan_id: str

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "enrollment"}

@app.post("/enrollments", status_code=201)
def create_enrollment(req: EnrollmentRequest):
    return {
        "status": "enrolled",
        "user_id": req.user_id,
        "plan_id": req.plan_id,
    }
