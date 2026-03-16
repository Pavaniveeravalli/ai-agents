import logging
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from backend.agents.community_events_agent import CommunityEventsAgent
from backend.schemas import EventRequest

logging.basicConfig(level=logging.INFO)

app = FastAPI()

agent = CommunityEventsAgent()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return FileResponse("frontend/index.html")

@app.post("/community-events")
def handle_request(request: EventRequest):

    logging.info(f"User Query: {request.user_query}")

    response = agent.generate_response(request)

    logging.info(f"Agent Response: {response}")

    return response