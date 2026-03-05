from pydantic import BaseModel
from typing import List, Optional



class StartupInput(BaseModel):
    startup_name: str
    industry: str
    stage: str
    monthly_revenue: int
    users: int
    problem_statement: str
    solution: str
    traction: str
    team_size: int
    funding_raised: int
    target_market: str
    business_model: str


class ReadinessOutput(BaseModel):
    readiness_score: int
    checklist: List[str]
    key_risks: List[str]
    investor_summary: str