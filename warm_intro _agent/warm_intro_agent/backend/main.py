from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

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

# Open index.html when server starts
@app.get("/")
def home():
    return FileResponse("../frontend/index.html")


users = [
    {"id": 1, "name": "Pavani", "role": "Frontend Developer", "company": "PitchMatter", "interests": ["AI", "Startups"]},
    {"id": 2, "name": "John", "role": "Investor", "company": "Angel Fund", "interests": ["B2B SaaS", "AI"]},
    {"id": 3, "name": "Ravi", "role": "Backend Developer", "company": "TechLabs", "interests": ["AI", "Fintech"]}
]


@app.get("/generate-intro/{user1_id}/{user2_id}")
def generate_intro(user1_id: int, user2_id: int):

    u1 = next((u for u in users if u["id"] == user1_id), None)
    u2 = next((u for u in users if u["id"] == user2_id), None)

    if not u1 or not u2:
        return {"error": "User not found"}

    common = list(set(u1["interests"]) & set(u2["interests"]))

    if common:
        reason = f"You both share interest in {', '.join(common)}."
    else:
        reason = f"There could be collaboration between {u1['role']} and {u2['role']}."

    message = f"""
Hi {u2['name']},

I'd like to introduce you to {u1['name']}, who is a {u1['role']} at {u1['company']}.

{reason}

Best regards,
Warm Intro Agent
"""

    return {"intro": message}