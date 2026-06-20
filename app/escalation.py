def get_escalation(category, priority):

    if priority == "High":
        return "Engineering Manager"

    mapping = {
        "Authentication": "Support L1",
        "Network": "Network Team",
        "Billing": "Finance Team",
        "Application": "Engineering Team",
        "General": "Support L1"
    }

    return mapping.get(
        category,
        "Support L1"
    )