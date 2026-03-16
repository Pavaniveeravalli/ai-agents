def build_prompt(data):

    prompt = f"""
You are an investor due diligence assistant.

Analyze the startup and generate:

1. Strength Signals
2. Risk Signals
3. Missing Information
4. Investor Risk Level

Startup Name: {data.startup_name}
Sector: {data.sector}
Stage: {data.stage}
Revenue: {data.revenue}
Team Size: {data.team_size}
Pitch: {data.pitch_summary}
"""

    return prompt