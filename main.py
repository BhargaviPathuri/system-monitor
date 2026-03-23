import time
import yaml
from core.monitor import get_system_metrics
from core.analyzer import analyze
from core.actions import take_action
from utils.logger import log

# Load config
with open("config.yaml") as f:
    config = yaml.safe_load(f)

while True:
    metrics = get_system_metrics()
    alerts = analyze(metrics, config)

    log(f"Metrics: {metrics}")

    if alerts:
        take_action(alerts)
        log(f"Alerts: {alerts}")

    time.sleep(config["interval"])