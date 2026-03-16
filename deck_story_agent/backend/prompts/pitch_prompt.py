def build_prompt(data):

    prompt = f"""
You are a startup pitch expert.

Analyze the startup pitch below.

Startup Name: {data.startup_name}
Industry: {data.industry}
Stage: {data.stage}

Problem:
{data.problem}

Solution:
{data.solution}

Provide:

1. Problem clarity score (1-10)
2. Solution clarity score (1-10)
3. Missing deck elements
4. Suggestions to improve pitch

Return clear professional feedback.
"""

    return prompt