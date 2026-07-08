from datetime import datetime
import os

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "system.log")

# Create the logs folder if it doesn't exist
os.makedirs(LOG_DIR, exist_ok=True)

def log(message):
    with open(LOG_FILE, "a") as file:
        file.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}\n")


def perform_healing(metrics):
    """
    Simulates automatic self-healing actions based on
    system health metrics.
    """

    if metrics["cpu"] > 80:
        action = "High CPU detected → Restarted compute service."

    elif metrics["memory"] > 80:
        action = "High Memory usage detected → Cleared memory cache."

    elif metrics["disk"] > 90:
        action = "Low Disk Space detected → Deleted temporary files."

    else:
        action = "System healthy. No healing action required."

    log(action)
    return actionself_healing.py