import random
from rules.validation_rules import validate_pitch
from prompts.pitch_prompt import build_prompt


class PitchDoctorAgent:

    def analyze(self, data):

        error = validate_pitch(data)

        if error:
            return {"error": error}

        prompt = build_prompt(data)

        return {
            "problem_score": random.randint(6, 9),
            "solution_score": random.randint(6, 9),
            "missing_elements": [
                "Market Size",
                "Competitor Analysis"
            ],
            "suggestions": [
                "Add TAM SAM SOM",
                "Show traction metrics",
                "Add competitor comparison slide"
            ]
        }