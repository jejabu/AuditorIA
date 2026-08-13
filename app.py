from flask import Flask, render_template, send_file

from modules.knowledge_base import KNOWLEDGE_BASE
from modules.load_wazuh_alerts import load_wazuh_alerts
from modules.report_generator import generate_report

app = Flask(__name__)


def calculate_global_risk(alerts):

    scores = []

    for alert in alerts:

        event = alert["event_type"]

        # Eventos informativos que NO deben afectar al riesgo
        if event in [
            "Authentication Success",
            "User Logoff"
        ]:
            continue

        if event in KNOWLEDGE_BASE:

            scores.append(
                KNOWLEDGE_BASE[event]["risk"]
            )

    if len(scores) == 0:
        return 0

    return round(sum(scores) / len(scores))


@app.route("/")
def dashboard():

    alerts = load_wazuh_alerts()

    risk = calculate_global_risk(alerts)

    if risk <= 20:

        risk_level = "Bajo"

    elif risk <= 50:

        risk_level = "Medio"

    elif risk <= 80:

        risk_level = "Alto"

    else:

        risk_level = "Crítico"

    enriched_alerts = []

    critical_count = 0
    high_count = 0
    medium_count = 0
    low_count = 0

    for alert in alerts:

        event = alert["event_type"]

        # Ocultar eventos informativos
        if event in [
            "Authentication Success",
            "User Logoff"
        ]:
            continue 

        if event not in KNOWLEDGE_BASE:
            continue

        info = KNOWLEDGE_BASE[event]

        severity = info["severity"]

        if severity == "Crítica":
            critical_count += 1

        elif severity == "Alta":
            high_count += 1

        elif severity == "Media":
            medium_count += 1

        else:
            low_count += 1

        enriched_alerts.append({

            "agent": alert["agent"],
            "event": event,
            "count": alert.get("count", 1),

            "severity": info["severity"],
            "impact": info["impact"],
            "remediation": info["remediation"],
            "risk": info["risk"]

        })

    return render_template(

        "dashboard.html",

        risk=risk,
        risk_level=risk_level,        

        alerts=enriched_alerts,

        critical_count=critical_count,
        high_count=high_count,
        medium_count=medium_count,
        low_count=low_count

    )


@app.route("/download-report")
def download_report():

    generate_report()

    return send_file(
        "reports/informe_auditoria.md",
        as_attachment=True
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",         port=5000,
        debug=True
    )
