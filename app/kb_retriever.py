import os


def get_kb(category):

    mapping = {
        "Authentication": "kb_authentication.txt",
        "Network": "kb_network.txt",
        "Billing": "kb_billing.txt",
        "Application": "kb_application.txt"
    }

    filename = mapping.get(category)

    if not filename:
        return "No KB article found."

    path = os.path.join(
        "data",
        "kb",
        filename
    )

    with open(path, "r") as file:
        return file.read()