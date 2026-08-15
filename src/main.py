
from fastapi import FastAPI, HTTPException
from src.analyzer import analyze_text
from src.schemas.text import TextRequest


app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Text Analyzer is running"}


@app.post("/analyze")
def analyze(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Text cannot be empty"
        )

    result = analyze_text(request.text)

    return {
        "input_text": request.text,
        "sentiment": result["label"],
        "confidence": round(result["score"], 4)
    }