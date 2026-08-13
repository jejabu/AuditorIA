import json


def load_alerts(path):
    """
    Carga alertas desde un archivo JSON.
    """

    with open(path, "r") as file:
        alerts = json.load(file)

    return alerts


if __name__ == "__main__":

    alerts = load_alerts("../data/alerts.json")

    print("\n=== ALERTAS CARGADAS ===\n")

    print(f"Total de alertas: {len(alerts)}\n")

    for alert in alerts:

        print(
            f"[{alert['agent']}] "
            f"{alert['event_type']} "
            f"(Severidad: {alert['severity']})"
        )
