# agent.py (no OpenAI)
from schemas import VerificationInput, VerificationOutput

class TrustVerificationAgent:
    def __init__(self):
        pass

    def verify(self, input_data: VerificationInput) -> VerificationOutput:
        text = input_data.text_to_verify.lower()
        
        if len(text) < 5:
            return VerificationOutput(
                credibility_score=0,
                reason="Text too short to verify",
                confidence_level="low"
            )
        
        if "earth revolves around the sun" in text:
            return VerificationOutput(
                credibility_score=95,
                reason="Scientific fact widely accepted",
                confidence_level="high"
            )
        
        if "moon is made of cheese" in text:
            return VerificationOutput(
                credibility_score=10,
                reason="Factually incorrect",
                confidence_level="low"
            )
        
        return VerificationOutput(
            credibility_score=50,
            reason="Statement unclear or unverifiable",
            confidence_level="medium"
        )