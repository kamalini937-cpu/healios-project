anomaly.py

CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 90

def detect_anomaly(metrics):
    """
    Detects whether the system is in an abnormal state
    based on CPU, memory, or disk usage.
    """

    if metrics["cpu"] > CPU_THRESHOLD:
        return True

    if metrics["memory"] > MEMORY_THRESHOLD:
        return True

    if metrics["disk"] > DISK_THRESHOLD:
        return True

    return False