def build_prompt(startup, industry, stage, location):

    prompt = f"""
    You are an investor concierge helping founders.

    Startup: {startup}
    Industry: {industry}
    Stage: {stage}
    Location: {location}

    Recommend top investor clubs and explain why they match.
    """

    return prompt