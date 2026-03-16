from pydantic import BaseModel

class StartupInput(BaseModel):
    startup_name: str
    sector: str
    stage: str
    revenue: int
    team_size: int
    pitch_summary: str