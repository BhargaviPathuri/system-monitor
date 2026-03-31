previous_state = {
    "cpu": False,
    "memory": False,
    "disk": False
}

def analyze(metrics, thresholds):
    alerts = []

    if metrics["cpu"] > thresholds["cpu"] and not previous_state["cpu"]:
        alerts.append("High CPU usage")
        previous_state["cpu"] = True
    elif metrics["cpu"] <= thresholds["cpu"]:
        previous_state["cpu"] = False

    if metrics["memory"] > thresholds["memory"] and not previous_state["memory"]:
        alerts.append("High Memory usage")
        previous_state["memory"] = True
    elif metrics["memory"] <= thresholds["memory"]:
        previous_state["memory"] = False

    if metrics["disk"] > thresholds["disk"] and not previous_state["disk"]:
        alerts.append("Disk almost full")
        previous_state["disk"] = True
    elif metrics["disk"] <= thresholds["disk"]:
        previous_state["disk"] = False

    return alerts  