from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from models.pitch_models import PitchInput
from agents.pitch_agent import PitchDoctorAgent
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

@app.get("/")
def home():
    return FileResponse(os.path.join(BASE_DIR, "frontend", "index.html"))

@app.post("/analyze")
def analyze_pitch(data: PitchInput):
    agent = PitchDoctorAgent()
    result = agent.analyze(data)
    return result