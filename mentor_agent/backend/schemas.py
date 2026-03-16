from pydantic import BaseModel


class MentorRequest(BaseModel):

    startup_name: str
    stage: str
    industry: str
    team_size: int
    revenue: int
    question: str