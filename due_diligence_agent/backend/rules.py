def run_rules(data):

    risks = []

    if data.team_size < 2:
        risks.append("Very small founding team")

    if data.revenue == 0 and data.stage.lower() == "series a":
        risks.append("No revenue for Series A stage")

    if len(data.pitch_summary) < 20:
        risks.append("Pitch description too short")

    return risks