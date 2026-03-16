from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import os
from agent import TrustVerificationAgent
from schemas import VerificationInput

app = FastAPI()

# Path to frontend folder
frontend_path = os.path.join(os.path.dirname(__file__), "../frontend")

# Mount static files (CSS, JS)
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

# Initialize agent (offline simulation)
agent = TrustVerificationAgent()

# Serve index.html at root
@app.get("/", response_class=HTMLResponse)
def read_index():
    with open(os.path.join(frontend_path, "index.html"), "r", encoding="utf-8") as f:
        return f.read()

# POST endpoint for verification
@app.post("/verify")
async def verify_text(input_data: VerificationInput):
    # Call the agent
    output = agent.verify(input_data)
    # Return JSON output
    return output.dict()