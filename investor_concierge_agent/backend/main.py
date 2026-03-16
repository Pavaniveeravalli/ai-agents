from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from agent import InvestorConciergeAgent

app = FastAPI()

# Enable CORS

app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)

# Serve frontend folder

app.mount("/static", StaticFiles(directory="../frontend"), name="static")

agent = InvestorConciergeAgent()

# When server opens → show index page

@app.get("/")
def home():

    return FileResponse("../frontend/index.html")

# API endpoint

@app.post("/investor-concierge")
def get_recommendations(data: dict):
    startup = data["startup"]
    industry = data["industry"]
    stage = data["stage"]
    location = data["location"]

    response = agent.generate_recommendations(
        startup,
        industry,
        stage,
        location
    )

    return response


