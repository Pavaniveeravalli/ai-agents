def apply_rules(data):
    suggestions = []
    if data.stage.lower() == "idea":
        suggestions.append("Validate your idea with potential customers.")
    if data.revenue == 0:
        suggestions.append("Focus on getting early traction.")
    if data.team_size < 2:
        suggestions.append("Consider adding a co-founder.")
    return suggestions