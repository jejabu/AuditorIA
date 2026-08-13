KNOWLEDGE_BASE = {

    # ==========================
    # ACTIVE DIRECTORY
    # ==========================

    "AS-REP Roasting": {
        "risk": 85,
        "severity": "Alta",
        "impact": "Obtención offline de credenciales de usuarios vulnerables.",
        "remediation": "Deshabilitar preautenticación Kerberos cuando no sea necesaria."
    },

    "Kerberoasting": {
        "risk": 90,
        "severity": "Alta",
        "impact": "Obtención de hashes de cuentas de servicio.",
        "remediation": "Utilizar contraseñas robustas y cuentas gMSA."
    },

    "Password Spraying": {
        "risk": 90,
        "severity": "Alta",
        "impact": "Compromiso potencial de múltiples cuentas corporativas.",
        "remediation": "Implementar MFA y bloqueo de cuentas."
    },

    "ACL Abuse": {
        "risk": 95,
        "severity": "Crítica",
        "impact": "Escalada de privilegios mediante permisos delegados.",
        "remediation": "Revisar permisos delegados y ACLs."
    },

    "SMB Signing Disabled": {
        "risk": 75,
        "severity": "Media",
        "impact": "Posibilidad de ataques NTLM Relay.",
        "remediation": "Habilitar SMB Signing."
    },

    "DCSync": {
        "risk": 100,
        "severity": "Crítica",
        "impact": "Extracción completa de hashes del dominio.",
        "remediation": "Revisar permisos de replicación."
    },

    "Password in Description": {
        "risk": 80,
        "severity": "Alta",
        "impact": "Exposición directa de credenciales.",
        "remediation": "Eliminar contraseñas de atributos AD."
    },

    "Default Password": {
        "risk": 85,
        "severity": "Alta",
        "impact": "Acceso no autorizado mediante credenciales conocidas.",
        "remediation": "Forzar cambio de contraseña."
    },

    "DNSAdmins Abuse": {
        "risk": 95,
        "severity": "Crítica",
        "impact": "Compromiso total del controlador de dominio.",
        "remediation": "Revisar pertenencia al grupo DNSAdmins."
    },

    "Unauthorized Admin Account": {
        "risk": 95,
        "severity": "Crítica",
        "impact": "Persistencia privilegiada no autorizada.",
        "remediation": "Auditar cuentas administrativas."
    },

    # ==========================
    # WINDOWS / ENDPOINT
    # ==========================

    "PowerShell Execution": {
        "risk": 85,
        "severity": "Alta",
        "impact": "Posible ejecución de código malicioso.",
        "remediation": "Aplicar AppLocker y monitorización Sysmon."
    },

    "Suspicious PowerShell": {
        "risk": 90,
        "severity": "Alta",
        "impact": "Posible ejecución de payloads ofuscados.",
        "remediation": "Restringir PowerShell y revisar scripts."
    },

    "Failed Logon": {
        "risk": 20,
        "severity": "Media",
        "impact": "Posible enumeración de usuarios.",
        "remediation": "Aplicar políticas de bloqueo."
    },

    "Privilege Escalation": {
        "risk": 95,
        "severity": "Crítica",
        "impact": "Obtención de privilegios elevados.",
        "remediation": "Aplicar principio de mínimo privilegio."
    },

    "Mimikatz Execution": {
        "risk": 100,
        "severity": "Crítica",
        "impact": "Extracción de credenciales en memoria.",
        "remediation": "Activar Credential Guard."
    },

    "Malicious Service Creation": {
        "risk": 90,
        "severity": "Alta",
        "impact": "Persistencia mediante servicios maliciosos.",
        "remediation": "Auditar creación de servicios."
    },

    "Persistence Mechanism": {
        "risk": 90,
        "severity": "Alta",
        "impact": "Persistencia de un atacante en el sistema.",
        "remediation": "Revisar tareas programadas y servicios."
    },

    "Lateral Movement": {
        "risk": 95,
        "severity": "Crítica",
        "impact": "Propagación del atacante por la red.",
        "remediation": "Segmentar red y monitorizar autenticaciones."
    },

    "Credential Dumping": {
        "risk": 100,
        "severity": "Crítica",
        "impact": "Obtención de credenciales del sistema.",
        "remediation": "Proteger LSASS y habilitar Credential Guard."
    },

    # ==========================
    # WEB
    # ==========================

    "SQL Injection": {
        "risk": 90,
        "severity": "Alta",
        "impact": "Acceso o modificación de bases de datos.",
        "remediation": "Utilizar consultas parametrizadas."
    },

    "Directory Listing": {
        "risk": 50,
        "severity": "Media",
        "impact": "Divulgación de información sensible.",
        "remediation": "Deshabilitar indexación de directorios."
    },

    "Information Disclosure": {
        "risk": 60,
        "severity": "Media",
        "impact": "Exposición de información interna.",
        "remediation": "Reducir información visible públicamente."
    },

    "Technology Disclosure": {
        "risk": 40,
        "severity": "Baja",
        "impact": "Facilita reconocimiento del entorno.",
        "remediation": "Ocultar banners y versiones."
    },

    "Weak Credentials": {
        "risk": 75,
        "severity": "Alta",
        "impact": "Acceso no autorizado mediante fuerza bruta.",
        "remediation": "Aplicar políticas robustas de contraseñas."
    },

    "Remote Code Execution": {
        "risk": 100,
        "severity": "Crítica",
        "impact": "Ejecución arbitraria de código.",
        "remediation": "Aplicar parches y validaciones."
    },

    # ==========================
    # SOC / THREATS
    # ==========================

    "Brute Force Attack": {
        "risk": 80,
        "severity": "Alta",
        "impact": "Compromiso de cuentas mediante fuerza bruta.",
        "remediation": "Aplicar MFA y bloqueo de cuentas."
    },

    "Ransomware Activity": {
        "risk": 100,
        "severity": "Crítica",
        "impact": "Cifrado masivo de información.",
        "remediation": "Aislar equipos y restaurar copias."
    },

    "Reverse Shell": {
        "risk": 95,
        "severity": "Crítica",
        "impact": "Control remoto no autorizado.",
        "remediation": "Bloquear conexiones salientes sospechosas."
    },

     "Authentication Success": {

    "severity": "Baja",

    "impact":
        "Inicio de sesión legítimo detectado.",

    "remediation":
        "No requiere acción.",

    "risk": 5
},

     "User Logoff": {

    "severity": "Baja",

    "impact":
        "Cierre normal de sesión.",

    "remediation":
        "No requiere acción.",

    "risk": 1
}
}
