import json
from datetime import datetime

LOG_FILE = "logs.json"

def log_evaluation(input_data, base_score, output_data):
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "input": input_data,
        "base_score": base_score,
        "output": output_data
    }

    try:
        with open(LOG_FILE, "r") as file:
            logs = json.load(file)
    except FileNotFoundError:
        logs = []

    logs.append(log_entry)

    with open(LOG_FILE, "w") as file:
        json.dump(logs, file, indent=4)