from ollama import chat


def generate_response(issue, kb_article):

    prompt = f"""
You are a support triage assistant.

Using the KB article, generate:

1. Suggested Resolution
2. Next Steps

Return ONLY the resolution text.

Do not include:
- Greetings
- Signatures
- Dear Customer
- Best Regards

Issue:
{issue}

Knowledge Base:
{kb_article}
"""

    response = chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]