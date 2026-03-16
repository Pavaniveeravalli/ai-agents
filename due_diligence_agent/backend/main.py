from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from schemas import StartupInput
from agent import DueDiligenceAgent

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve frontend folder
app.mount("/frontend", StaticFiles(directory="../frontend"), name="frontend")

# Open index.html automatically
@app.get("/")
def home():
    return FileResponse("../frontend/index.html")

agent = DueDiligenceAgent()

@app.post("/analyze")
def analyze_startup(data: StartupInput):
    result = agent.analyze(data)
    return result