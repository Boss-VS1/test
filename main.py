from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from model import analyze_image

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ImageRequest(BaseModel):
    image: str

@app.get("/")
def home():
    return {"message": "AI Service Running 🚀"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(request: ImageRequest):
    result = analyze_image(request.image)

    return {
        "alert": {
            "status": result["status"],
            "confidence": result["confidence"]
        },
        "message": result["message"]
    }