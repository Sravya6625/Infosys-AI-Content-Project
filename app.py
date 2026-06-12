from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from generator import generate_content

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve your index.html
@app.get("/")
def home():
    return FileResponse("index.html")


@app.get("/generate")
def generate(
    topic: str,
    audience: str,
    industry: str,
    content_type: str,
    tone: str,
    objective: str,
    required_words: int = 200
):

    result = generate_content(
        topic,
        tone,
        audience,
        objective,
        industry,
        content_type,
        "Paragraph",
        "None",
        False,
        required_words
    )

    return {
        "content": result,
        "word_count": len(result.split())
    }