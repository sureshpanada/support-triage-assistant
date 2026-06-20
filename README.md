# Support Triage Assistant

## Overview

Support Triage Assistant is an AI-powered service that helps support teams process incoming support tickets by:

- Classifying issues into categories
- Determining ticket priority
- Retrieving relevant Knowledge Base (KB) or SOP content
- Generating suggested responses
- Recommending escalation paths

The goal is to reduce manual triage effort and provide faster, more consistent support responses.

---

## Features

- Ticket classification
- Priority detection
- Knowledge Base retrieval
- AI-generated suggested responses
- Escalation recommendations
- REST APIs using FastAPI
- Swagger/OpenAPI documentation

---

## Architecture

```text
                 Support Ticket
                        │
                        ▼
                Issue Classification
                        │
                        ▼
                Priority Detection
                        │
                        ▼
                 KB/SOP Retrieval
                        │
                        ▼
                Llama 3 (Ollama)
                        │
                        ▼
              Suggested Resolution
                        │
                        ▼
                 Escalation Path
                        │
                        ▼
                     FastAPI
```

---

## Tech Stack

- Python 3.11+
- FastAPI
- Ollama
- Llama 3
- Pydantic

---

## Project Structure

```text
app/
├── main.py
├── classifier.py
├── router.py
├── kb_retriever.py
├── llm.py
├── escalation.py
└── models.py

data/
└── kb/
    ├── kb_authentication.txt
    ├── kb_network.txt
    ├── kb_billing.txt
    └── kb_application.txt

README.md
requirements.txt
```

---

## Knowledge Base Articles

The project includes sample KB articles for:

- Authentication Issues
- Network Issues
- Billing Issues
- Application Issues

These articles are used to provide context for suggested resolutions.

---

## Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd support-triage-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Llama 3

```bash
ollama pull llama3
```

### 4. Start Application

```bash
uvicorn app.main:app --reload
```

### 5. Open Swagger UI

```text
http://localhost:8000/docs
```

---

## API Endpoints

### Health Check

**Request**

```http
GET /health
```

**Response**

```json
{
  "status": "UP"
}
```

---

### Triage Ticket

**Request**

```http
POST /triage
```

```json
{
  "issue": "I cannot login to my account"
}
```

**Response**

```json
{
  "category": "Authentication",
  "priority": "Medium",
  "suggested_response": "Clear browser cache and request a new password reset link if you are unable to log in to your account. If the issue persists, contact Support L1 for further assistance.",
  "escalation": "Support L1"
}
```

---

## Classification Rules

| Keywords | Category |
|-----------|----------|
| login, password, signin | Authentication |
| vpn, network, internet | Network |
| payment, refund, billing | Billing |
| error, bug, exception | Application |
| Others | General |

---

## Priority Rules

| Keywords | Priority |
|-----------|----------|
| outage, down, critical, production | High |
| cannot, unable, failed | Medium |
| Others | Low |

---

## Sample Test Cases

### Authentication

```json
{
  "issue": "I cannot login to my account"
}
```

Expected:

```json
{
  "category": "Authentication",
  "priority": "Medium"
}
```

---

### Network

```json
{
  "issue": "VPN connection keeps disconnecting"
}
```

Expected:

```json
{
  "category": "Network",
  "priority": "Low"
}
```

---

### Billing

```json
{
  "issue": "I was charged twice for my subscription"
}
```

Expected:

```json
{
  "category": "Billing",
  "priority": "Low"
}
```

---

### Critical Incident

```json
{
  "issue": "Production system is down"
}
```

Expected:

```json
{
  "priority": "High"
}
```

---

## Example Flow

```text
Support Ticket
      │
      ▼
Category Detection
      │
      ▼
Priority Assignment
      │
      ▼
KB Retrieval
      │
      ▼
Llama 3 Response Generation
      │
      ▼
Suggested Resolution
      │
      ▼
Escalation Recommendation
```

---

## Future Enhancements

- Semantic KB search using embeddings
- ChromaDB integration
- Ticket sentiment analysis
- SLA prediction
- Confidence scoring
- Multi-language support
- Ticket assignment automation
- Integration with Jira/ServiceNow/Zendesk

---

## Author

Created by Suresh P as part of the Support Triage Assistant mini-project.