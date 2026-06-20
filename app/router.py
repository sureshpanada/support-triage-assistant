def get_priority(issue: str):

    issue = issue.lower()

    if any(word in issue for word in [
        "production",
        "critical",
        "outage",
        "down"
    ]):
        return "High"

    if any(word in issue for word in [
        "cannot",
        "unable",
        "failed"
    ]):
        return "Medium"

    return "Low"