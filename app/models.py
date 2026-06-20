from pydantic import BaseModel


class TicketRequest(BaseModel):
    issue: str