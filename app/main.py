"""FastAPI app for ticket triage bot."""
import time
import uuid

from fastapi import FastAPI, HTTPException

from .classifier import classify_ticket
from .config import settings
from .models import ClassificationResult, TicketInput, TriageResult, TicketResponse
from .responder import generate_response

app = FastAPI(title="Ticket Triage Bot", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/taxonomy")
def taxonomy():
    from .schemas import TAXONOMY
    return TAXONOMY


@app.post("/triage", response_model=TriageResult)
def triage(ticket: TicketInput):
    start = time.time()
    req_id = str(uuid.uuid4())
    classification = classify_ticket(ticket.subject, ticket.body, {"name": ticket.user_name, "department": ticket.user_department})
    response = generate_response(ticket.model_dump(), classification)
    elapsed = (time.time() - start) * 1000
    return TriageResult(
        classification=ClassificationResult(**classification),
        suggested_response=TicketResponse(**response),
        processing_time_ms=elapsed,
        request_id=req_id,
    )


@app.post("/classify")
def classify_only(ticket: TicketInput):
    classification = classify_ticket(ticket.subject, ticket.body)
    return ClassificationResult(**classification)


@app.post("/respond")
def respond_only(ticket: TicketInput, classification: ClassificationResult):
    response = generate_response(ticket.model_dump(), classification.model_dump())
    return TicketResponse(**response)


@app.post("/batch")
def batch_triage(tickets: list[TicketInput]):
    return [triage(t) for t in tickets]
