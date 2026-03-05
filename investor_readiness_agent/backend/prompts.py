def build_prompt(data):
    return f"""
You are an expert startup investor evaluator.

Analyze the following startup:

Startup Name: {data.startup_name}
Industry: {data.industry}
Stage: {data.stage}
Monthly Revenue: {data.monthly_revenue}
Users: {data.users}
Problem: {data.problem_statement}
Solution: {data.solution}
Traction: {data.traction}
Team Size: {data.team_size}
Funding Raised: {data.funding_raised}
Target Market: {data.target_market}
Business Model: {data.business_model}

Return output in this format:

Readiness Score: <number>
Checklist:
- bullet points

Key Risks:
- bullet points

Investor Summary:
1 short professional paragraph
"""