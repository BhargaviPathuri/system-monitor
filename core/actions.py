import os

def take_action(alerts):
    for alert in alerts:
        print(f"[ALERT] {alert}")

        # Example: auto action
        if "High CPU" in alert:
            print("⚠️ Consider closing heavy applications")