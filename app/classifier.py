def classify(issue: str):

    issue = issue.lower()

    if any(word in issue for word in [
        "login",
        "password",
        "signin",
        "authentication"
    ]):
        return "Authentication"

    if any(word in issue for word in [
        "vpn",
        "network",
        "internet",
        "connectivity"
    ]):
        return "Network"

    if any(word in issue for word in [
        "payment",
        "refund",
        "billing",
        "charged"
    ]):
        return "Billing"

    if any(word in issue for word in [
        "error",
        "bug",
        "exception"
    ]):
        return "Application"

    return "General"