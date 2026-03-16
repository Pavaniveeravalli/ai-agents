class MentorAgent:

    def get_advice(self, request):

        advice = f"""
Advice:
Since your startup {request.startup_name} is in the {request.industry} industry at the {request.stage} stage, you should focus on understanding customer needs.

Reason:
Early-stage startups must validate their idea with real users before scaling.

Next Steps:
1. Talk to at least 10 potential customers in the {request.industry} space.
2. Build a simple MVP to test your idea.
3. Collect feedback and improve the product.

Risks:
Avoid building too many features before validating the real customer problem.
"""

        return {
            "ai_advice": advice
        }