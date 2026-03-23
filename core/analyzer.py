def analyze(metrics, thresholds):
    alerts = []

    if metrics["cpu"] > thresholds["cpu"]:
        alerts.append("High CPU usage")

    if metrics["memory"] > thresholds["memory"]:
        alerts.append("High Memory usage")

    if metrics["disk"] > thresholds["disk"]:
        alerts.append("Disk almost full")

    return alerts