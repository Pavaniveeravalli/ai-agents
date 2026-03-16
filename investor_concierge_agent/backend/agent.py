from rules import filter_clubs

class InvestorConciergeAgent:

    def generate_recommendations(self, startup, industry, stage, location):

        clubs = filter_clubs(industry)

        result = []

        for club in clubs:
            result.append({
                "name": club,
                "focus": "Early stage startups",
                "location": location,
                "reason": f"Matches {industry} industry",
                "approach": "Attend investor events or apply online"
            })

        return {
            "startup": startup,
            "clubs": result
        }