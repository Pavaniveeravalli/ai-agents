def calculate_base_score(data):
    score = 0

    # Stage scoring
    if data.stage.lower() == "revenue":
        score += 30
    elif data.stage.lower() == "mvp":
        score += 20
    elif data.stage.lower() == "idea":
        score += 10

    # Revenue scoring
    if data.monthly_revenue > 100000:
        score += 20
    elif data.monthly_revenue > 0:
        score += 10

    # Users scoring
    if data.users > 1000:
        score += 15
    elif data.users > 100:
        score += 10

    # Team scoring
    if data.team_size >= 3:
        score += 15
    elif data.team_size >= 2:
        score += 10

    return min(score, 100)