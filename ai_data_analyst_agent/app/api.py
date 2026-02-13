import os
from fastapi import FastAPI, UploadFile, File, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
import shutil

from app.auth import authenticate_user, create_access_token, get_current_user
from app.main import run_agent
from app import config

app = FastAPI(title="AI Data Analyst API")

class AnalyzeResponse(BaseModel):
    analysis: dict
    charts: list
    insights: str

@app.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form.username, form.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token({"sub": user["email"]})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze(
    file: UploadFile = File(...),
    user: str = Depends(get_current_user)
):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Only CSV files are supported")

    os.makedirs("datasets", exist_ok=True)
    safe_name = os.path.basename(file.filename)
    path = os.path.join("datasets", safe_name)

    max_bytes = config.MAX_UPLOAD_MB * 1024 * 1024
    total = 0
    with open(path, "wb") as f:
        while True:
            chunk = await file.read(1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > max_bytes:
                raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="File too large")
            f.write(chunk)

    try:
        return run_agent(path)
    finally:
        await file.close()
