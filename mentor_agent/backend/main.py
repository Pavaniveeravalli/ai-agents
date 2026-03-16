from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from schemas import MentorRequest
from agent import MentorAgent

app = FastAPI()

mentor = MentorAgent()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# This opens index.html automatically
@app.get("/")
def home():
    return FileResponse("../frontend/index.html")


@app.post("/mentor-advice")
def mentor_advice(request: MentorRequest):

    result = mentor.get_advice(request)

    return result