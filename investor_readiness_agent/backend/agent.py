class InvestorReadinessAgent:

    def evaluate(self, data, base_score):

        checklist = []
        risks = []

        # Revenue logic
        if data.monthly_revenue <= 0:
            checklist.append("Start generating consistent revenue")
            risks.append("No revenue validation")

        # Users logic
        if data.users < 100:
            checklist.append("Increase user acquisition")
            risks.append("Low market traction")

        # Team logic
        if data.team_size < 2:
            checklist.append("Build a stronger founding team")
            risks.append("Single founder dependency")

        # Stage logic
        if data.stage.lower() == "idea":
            checklist.append("Build MVP and validate product-market fit")
            risks.append("Unvalidated product concept")

        investor_summary = (
            f"{data.startup_name} operates in the {data.industry} sector at {data.stage} stage. "
            f"The startup currently has {data.users} users and revenue of {data.monthly_revenue}. "
            f"Based on current traction and team strength, investor readiness score is {base_score}/100."
        )

        return {
            "readiness_score": base_score,
            "checklist": checklist,
            "key_risks": risks,
            "investor_summary": investor_summary
        }