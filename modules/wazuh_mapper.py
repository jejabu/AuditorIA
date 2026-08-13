def map_event(description):

    mappings = {

        "Logon Failure - Unknown user or bad password":
            "Failed Logon",

        "Windows Logon Success":
            "Authentication Success",

        "Windows User Logoff":
            "User Logoff",

        "PowerShell":
            "PowerShell Execution",

        "Windows PowerShell":
            "PowerShell Execution"
    }

    for key in mappings:

        if key.lower() in description.lower():

            return mappings[key]

    return None
