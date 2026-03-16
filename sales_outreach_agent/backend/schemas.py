from pydantic import BaseModel

class OutreachRequest(BaseModel):
    startup_name: str
    product: str
    target_industry: str
    target_role: str
    goal: str