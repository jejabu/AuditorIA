import json

from modules.wazuh_mapper import map_event
from modules.knowledge_base import KNOWLEDGE_BASE

WAZUH_ALERTS = "/var/ossec/logs/alerts/alerts.json"

risk_scores = []

with open(WAZUH_ALERTS, "r") as file:

    lines = file.readlines()

for line in lines[-200:]:

    try:

        alert = json.loads(line)

        description = alert.get(
            "rule", {}
        ).get(
            "description", ""
        )

        mapped_event = map_event(
            description
        )

        if mapped_event:

            if mapped_event in KNOWLEDGE_BASE:

                risk = KNOWLEDGE_BASE[
                    mapped_event
                ]["risk"]

                risk_scores.append(risk)

                print(
                    f"{mapped_event}: {risk}"
                )

    except Exception:
        pass


if len(risk_scores) > 0:

    global_risk = round(
        sum(risk_scores) /
        len(risk_scores)
    )

else:

    global_risk = 0

print("\n=== RIESGO GLOBAL ===")
print(f"{global_risk}/100")
