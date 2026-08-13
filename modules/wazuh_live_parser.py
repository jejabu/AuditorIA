import json

from modules.wazuh_mapper import map_event

WAZUH_ALERTS = "/var/ossec/logs/alerts/alerts.json"

print("\n=== EVENTOS WAZUH ===\n")

contador = 0

with open(WAZUH_ALERTS, "r") as file:

    for line in file:

        try:

            alert = json.loads(line)

            agent = alert.get("agent", {}).get("name", "Unknown")

            rule = alert.get("rule", {}).get("description", "Unknown")

            level = alert.get("rule", {}).get("level", 0)

            mapped_event = map_event(rule)

            if mapped_event:

                print(f"[{agent}] {rule}")

                print(f"  ↳ AuditorIA: {mapped_event}")

                print(f"  ↳ Nivel Wazuh: {level}")

                print("-" * 50)

                contador += 1

                if contador >= 20:
                    break

        except Exception:
            pass

print(f"\nTotal mostrados: {contador}")
