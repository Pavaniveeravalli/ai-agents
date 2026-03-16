from pydantic import BaseModel

class VerificationInput(BaseModel):
    text_to_verify: str

class VerificationOutput(BaseModel):
    credibility_score: int
    reason: str
    confidence_level: str