# AuditorIA

## Plataforma modular para análisis y evaluación de eventos de seguridad

AuditorIA es un proyecto de ciberseguridad desarrollado como parte de un laboratorio de auditoría de infraestructura corporativa.

La plataforma permite procesar eventos de seguridad, asignar niveles de riesgo, analizar su impacto y generar recomendaciones de remediación mediante una arquitectura modular en Python.


![AuditorIA Dashboard](docs/images/2026-08-13_18-0513-08-2026.png)

El proyecto incorpora un conjunto de alertas de demostración y un módulo preparado para procesar eventos reales procedentes de Wazuh.

---

## Características

- Carga y procesamiento de alertas de seguridad en formato JSON.
- Clasificación de eventos mediante una base de conocimiento.
- Evaluación del riesgo global de la organización.
- Análisis de criticidad e impacto.
- Generación de recomendaciones de remediación.
- Generación de informes de auditoría.
- Dashboard web desarrollado con Flask.
- Integración con eventos reales de Wazuh.
- Arquitectura modular orientada a análisis de seguridad.

---

## Arquitectura

```text
                    ┌─────────────────────┐
                    │        Wazuh        │
                    │ Eventos de seguridad│
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  Wazuh Live Parser  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    Event Mapper     │
                    └──────────┬──────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────┐
│                     AuditorIA                       │
│                                                     │
│  ┌──────────────┐   ┌──────────────┐                │
│  │ Risk Scoring │   │ AI Analyzer  │                │
│  └──────────────┘   └──────────────┘                │
│                                                     │
│  ┌──────────────────┐  ┌────────────────────────┐   │
│  │ Knowledge Base   │  │ Remediation Engine     │   │
│  └──────────────────┘  └────────────────────────┘   │
└──────────────────────────────┬──────────────────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  Dashboard / Report │
                    └─────────────────────┘
```

---

## Flujo de funcionamiento

El procesamiento de AuditorIA sigue el siguiente flujo:

```text
Alertas
   ↓
Carga y normalización
   ↓
Clasificación del evento
   ↓
Evaluación del riesgo
   ↓
Análisis de impacto
   ↓
Recomendaciones de remediación
   ↓
Informe / Dashboard
```

---

## Tecnologías

- Python
- Flask
- Wazuh
- JSON
- HTML / CSS
- Linux
- Windows / Active Directory
- Git / GitHub

---

## Estructura del proyecto

```text
AuditorIA/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── alerts.json
│
├── modules/
│   ├── ai_analyzer.py
│   ├── knowledge_base.py
│   ├── load_wazuh_alerts.py
│   ├── remediation_engine.py
│   ├── report_generator.py
│   ├── risk_from_wazuh.py
│   ├── risk_scoring.py
│   ├── wazuh_live_parser.py
│   ├── wazuh_mapper.py
│   └── wazuh_parser.py
│
├── reports/
│   └── informe_auditoria.md
│
├── static/
│
└── templates/
    └── dashboard.html
```

---

## Instalación

Clonar el repositorio:

```bash
git clone <URL_DEL_REPOSITORIO>
cd AuditorIA
```

Crear un entorno virtual:

```bash
python3 -m venv venv
source venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

---

## Ejecución

Iniciar la aplicación:

```bash
python app.py
```

La aplicación estará disponible en:

```text
http://127.0.0.1:5000
```

El dashboard muestra el nivel de riesgo global, las alertas procesadas y los hallazgos identificados.

---

## Dataset de demostración

El archivo:

```text
data/alerts.json
```

contiene un conjunto de eventos de demostración utilizado para ejecutar AuditorIA sin necesidad de disponer de un servidor Wazuh.

Este dataset permite reproducir el flujo de análisis y visualizar los resultados del sistema.

---

## Integración con Wazuh

AuditorIA incluye un módulo para procesar eventos reales generados por Wazuh.

El módulo `wazuh_live_parser.py` lee los eventos desde el archivo de alertas de Wazuh y los procesa mediante `wazuh_mapper.py`, que normaliza determinados eventos para su posterior análisis.

Ejemplo de flujo:

```text
Wazuh
   ↓
alerts.json
   ↓
wazuh_live_parser.py
   ↓
wazuh_mapper.py
   ↓
AuditorIA
```

La integración requiere una instalación de Wazuh accesible en el sistema donde se ejecuta AuditorIA.

---

## Alcance y limitaciones

AuditorIA se ha desarrollado como una plataforma de demostración y aprendizaje orientada al análisis de eventos de seguridad.

El proyecto no pretende sustituir un SIEM completo, sino demostrar la integración entre monitorización de seguridad, evaluación de riesgos y generación de recomendaciones.

Los eventos incluidos en `data/alerts.json` son datos de demostración y no representan información real de una organización.

---

## Licencia

Este proyecto se publica con fines educativos y de portfolio profesional.
