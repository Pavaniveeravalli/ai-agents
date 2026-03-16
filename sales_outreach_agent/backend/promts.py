def build_prompt(data):

    prompt = f"""
You are a B2B sales expert.

Startup: {data.startup_name}
Product: {data.product}
Target Industry: {data.target_industry}
Target Role: {data.target_role}
Goal: {data.goal}

Generate:
1 subject line
1 outreach email
1 LinkedIn message
"""

    return prompt