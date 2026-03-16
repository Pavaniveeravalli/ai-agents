from pydantic import BaseModel
from typing import List

class InvestorClub(BaseModel):
    name: str
    focus: str
    location: str
    reason: str
    approach: str

class ConciergeResponse(BaseModel):
    startup: str
    clubs: List[InvestorClub]