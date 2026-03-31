import time
import yaml
from core.monitor import get_system_metrics
from core.analyzer import analyze
from core.actions import take_action

with open("config.yaml") as f:
    config = yaml.safe_load(f)

while True:
    metrics = get_system_metrics()
    alerts = analyze(metrics, config)

    if alerts:
        take_action(alerts)

    time.sleep(config["interval"])