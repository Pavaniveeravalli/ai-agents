from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import os

from models import StartupInput
from rules import calculate_base_score
from agent import InvestorReadinessAgent
from logger import log_evaluation

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = InvestorReadinessAgent()


# ⭐ FRONTEND INDEX PAGE SERVE
@app.get("/")
def serve_index():
    return FileResponse("../frontend/index.html")


# ⭐ API
@app.post("/evaluate")
def evaluate_startup(data: StartupInput):
    base_score = calculate_base_score(data)
    result = agent.evaluate(data, base_score)

    log_evaluation(data.dict(), base_score, result)

    return result