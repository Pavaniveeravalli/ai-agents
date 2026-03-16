from rules import run_rules
from prompts import build_prompt

class DueDiligenceAgent:

    def analyze(self, data):

        rule_risks = run_rules(data)

        prompt = build_prompt(data)

        # Mock AI response (for MVP)
        ai_analysis = {
            "strengths": [
                "Growing market opportunity"
            ],
            "risks": rule_risks,
            "missing_info": [
                "Customer traction",
                "Competition analysis"
            ],
            "risk_level": "Medium"
        }

        return ai_analysis