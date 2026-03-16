from fastapi import FastAPI
from pydantic import BaseModel
from agent import generate_outreach
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temporary storage
database = []

class OutreachRequest(BaseModel):
    startup_name: str
    product: str
    target_industry: str
    target_role: str
    goal: str


@app.get("/")
def home():
    return {"message": "Sales Outreach Agent Running"}


@app.post("/generate-outreach")
def generate(request: OutreachRequest):

    result = generate_outreach(request)

    record = {
        "input": request.model_dump(),
        "output": result
    }

    database.append(record)

    return result


@app.get("/outreach-history")
def get_history():
    return database