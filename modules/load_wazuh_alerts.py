import json


def load_wazuh_alerts():

    with open("data/alerts.json", "r") as file:

        alerts = json.load(file)

    return alerts
