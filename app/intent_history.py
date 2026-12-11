from datetime import datetime
from zoneinfo import ZoneInfo
import json
import os


def record_intent(intent, status, message):

    history_file = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "intent_history.json"
    )

    try:
        with open(history_file, "r") as file:
            history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    india_time = datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).strftime("%Y-%m-%d %H:%M:%S")

    history.append({
        "time": india_time,
        "intent": intent,
        "status": status,
        "message": message
    })

    with open(history_file, "w") as file:
        json.dump(history, file, indent=4)