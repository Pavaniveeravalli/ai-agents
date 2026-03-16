from pydantic import BaseModel
from typing import List

class PitchInput(BaseModel):
    startup_name: str
    industry: str
    stage: str
    problem: str
    solution: str


class PitchOutput(BaseModel):
    problem_score: int
    solution_score: int
    missing_elements: List[str]
    suggestions: List[str]