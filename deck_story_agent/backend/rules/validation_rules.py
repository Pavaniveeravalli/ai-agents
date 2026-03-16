def validate_pitch(data):

    if len(data.problem) < 20:
        return "Problem description too short"

    if len(data.solution) < 20:
        return "Solution description too short"

    return None