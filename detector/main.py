
import json
import sys
from datetime import datetime

def load_data(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def analyze(baseline, current):
    alerts = []
    for user, base_activity in baseline.items():
        current_activity = current.get(user)
        if not current_activity:
            continue

        for key, value in base_activity.items():
            if current_activity.get(key) != value:
                alerts.append({
                    "user": user,
                    "activity": key,
                    "baseline": value,
                    "current": current_activity.get(key)
                })
    return alerts

def report(alerts):
    print("Insider Threat Behavior Deviation Report")
    print("Generated:", datetime.utcnow(), "UTC\n")

    if not alerts:
        print("No abnormal behavior detected.")
        return

    for a in alerts:
        print(f"[ALERT] User: {a['user']}")
        print(f" Activity : {a['activity']}")
        print(f" Baseline : {a['baseline']}")
        print(f" Current  : {a['current']}\n")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python main.py baseline.json current.json")
        sys.exit(1)

    baseline = load_data(sys.argv[1])
    current = load_data(sys.argv[2])
    alerts = analyze(baseline, current)
    report(alerts)
