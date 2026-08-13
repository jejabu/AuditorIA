import json

from modules.knowledge_base import KNOWLEDGE_BASE


def load_alerts(path):

    with open(path, "r") as file:
        return json.load(file)


def show_remediations(alerts):

    print("\n=== REMEDIACIONES ===\n")

    for alert in alerts:

        event = alert["event_type"]

        if event not in KNOWLEDGE_BASE:

            continue

        remediation = KNOWLEDGE_BASE[event]["remediation"]

        print(f"EVENTO: {event}")

        print(f"REMEDIACION: {remediation}")

        print("-" * 50)


if __name__ == "__main__":

    alerts = load_alerts(
        "../data/alerts.json"
    )

    show_remediations(alerts)
