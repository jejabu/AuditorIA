import json

from modules.knowledge_base import KNOWLEDGE_BASE


def load_alerts(path):

    with open(path, "r") as file:
        return json.load(file)


def analyze_alerts(alerts):

    print("\n=== ANALISIS IA ===\n")

    for alert in alerts:

        event = alert["event_type"]

        if event not in KNOWLEDGE_BASE:

            continue

        info = KNOWLEDGE_BASE[event]

        print(f"EVENTO: {event}")

        print(
            f"CRITICIDAD: "
            f"{info['severity']}"
        )

        print(
            f"IMPACTO: "
            f"{info['impact']}"
        )

        print(
            f"REMEDIACION: "
            f"{info['remediation']}"
        )

        print("-" * 50)


if __name__ == "__main__":

    alerts = load_alerts(
        "../data/alerts.json"
    )

    analyze_alerts(alerts)
