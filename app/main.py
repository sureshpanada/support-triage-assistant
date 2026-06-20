from fastapi import FastAPI
from app.llm import generate_response
from app.escalation import get_escalation
from app.models import TicketRequest
from app.classifier import classify
from app.router import get_priority
from app.kb_retriever import get_kb

app = FastAPI()


@app.get("/health")
def health():
    return {
        "status": "UP"
    }


@app.post("/triage")
def triage(request: TicketRequest):

    category = classify(
        request.issue
    )

    priority = get_priority(
        request.issue
    )

    kb_article = get_kb(category)

    suggested_response = generate_response(
        request.issue,
        kb_article
    )

    escalation = get_escalation(
        category,
        priority
    )

    return {
        "category": category,
        "priority": priority,
        "suggested_response": suggested_response,
        "escalation": escalation
    }   