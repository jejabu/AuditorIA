from modules.load_wazuh_alerts import load_wazuh_alerts
from modules.knowledge_base import KNOWLEDGE_BASE
from datetime import datetime

def generate_report():

    alerts = load_wazuh_alerts()

    report = []

    fecha = datetime.now().strftime(
        "%d/%m/%Y %H:%M"
)

    report.append("# Informe AuditorIA\n")

    report.append(
        f"**Fecha:** {fecha}\n"
)

    report.append(
        "**Empresa auditada:** Tokio School S.L.\n"
)

    report.append("## Resumen Ejecutivo\n")

    risk_scores = []

    for alert in alerts:

        event = alert["event_type"]

        if event in [
            "Authentication Success",
            "User Logoff"
        ]:
            continue

        if event in KNOWLEDGE_BASE:

            risk_scores.append(
                KNOWLEDGE_BASE[event]["risk"]
            )

    global_risk = 0

    if len(risk_scores) > 0:

      global_risk = round(
          sum(risk_scores) /
          len(risk_scores)
    )

    report.append(
        f"**Riesgo Global:** {global_risk}/100\n"
    )

    report.append(
        f"Total de alertas detectadas: {len(alerts)}\n"
    )

    report.append("---\n")

    for alert in alerts:

        event = alert["event_type"]

        if event in [
            "Authentication Success",
            "User Logoff"
        ]:
            continue

        if event not in KNOWLEDGE_BASE:
            continue

        info = KNOWLEDGE_BASE[event]

        report.append(
            f"## {event}\n"
        )

        report.append(
            f"**Equipo:** {alert['agent']}\n"
        )

        report.append(
            f"**Ocurrencias:** {alert.get('count',1)}\n"
        )

        report.append(
            f"**Criticidad:** {info['severity']}\n"
        )

        report.append(
            f"**Impacto:** {info['impact']}\n"
        )

        report.append(
            f"**Remediación:** {info['remediation']}\n"
        )

        report.append("\n---\n")

    with open(
        "reports/informe_auditoria.md",
        "w"
    ) as file:

        file.write(
            "\n".join(report)
        )

    return True
