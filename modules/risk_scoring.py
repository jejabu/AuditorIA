import json

from modules.knowledge_base import KNOWLEDGE_BASE


def load_alerts(path):

    with open(path, "r") as file:
        return json.load(file)


def calculate_risk(alerts):

    scores = []

    for alert in alerts:

        event = alert["event_type"]

        if event in KNOWLEDGE_BASE:

            score = KNOWLEDGE_BASE[event]["risk"]

        else:

            score = 50

        scores.append(score)

        print(
            f"{event}: {score}"
        )

    global_risk = round(
        sum(scores) / len(scores)
    )

    return global_risk


if __name__ == "__main__":

    alerts = load_alerts(
        "../data/alerts.json"
    )

    print(
        "\n=== RIESGO ORGANIZACIONAL ===\n"
    )

    global_risk = calculate_risk(
        alerts
    )

    print(
        f"\nRIESGO GLOBAL: {global_risk}/100"
    )
