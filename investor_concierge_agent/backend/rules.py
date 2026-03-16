def filter_clubs(industry):

    if industry.lower() == "healthtech":
        return ["Indian Angel Network", "HealthTech Angels"]

    if industry.lower() == "ai":
        return ["AngelList Syndicates", "AI Fund"]

    return ["General Angel Network"]