# Informe AuditorIA

**Fecha:** 01/08/2026 14:31

**Empresa auditada:** Tokio School S.L.

## Resumen Ejecutivo

**Riesgo Global:** 77/100

Total de alertas detectadas: 5

---

## PowerShell Execution

**Equipo:** DC01

**Ocurrencias:** 1

**Criticidad:** Alta

**Impacto:** Posible ejecución de código malicioso.

**Remediación:** Aplicar AppLocker y monitorización Sysmon.


---

## Password Spraying

**Equipo:** DC01

**Ocurrencias:** 1

**Criticidad:** Alta

**Impacto:** Compromiso potencial de múltiples cuentas corporativas.

**Remediación:** Implementar MFA y bloqueo de cuentas.


---

## DCSync

**Equipo:** DC01

**Ocurrencias:** 1

**Criticidad:** Crítica

**Impacto:** Extracción completa de hashes del dominio.

**Remediación:** Revisar permisos de replicación.


---

## SQL Injection

**Equipo:** WEB01

**Ocurrencias:** 1

**Criticidad:** Alta

**Impacto:** Acceso o modificación de bases de datos.

**Remediación:** Utilizar consultas parametrizadas.


---

## Failed Logon

**Equipo:** WKS01

**Ocurrencias:** 1

**Criticidad:** Media

**Impacto:** Posible enumeración de usuarios.

**Remediación:** Aplicar políticas de bloqueo.


---
