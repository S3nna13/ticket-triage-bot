"""First response generation."""
import anthropic

from .config import settings

SYSTEM_PROMPT = """You are an IT support responder. Generate a professional, empathetic first response to a support ticket.

Include:
- greeting
- acknowledgment of the issue
- initial_steps: list of troubleshooting steps the user can try now
- escalation_note: if critical/high priority, include escalation info
- expected_timeline: when they can expect resolution
- closing: professional sign-off

Tone: professional, empathetic, concise. Include specific steps based on the category."""

client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)


def generate_response(ticket: dict, classification: dict) -> dict:
    """Generate a first response for a ticket."""
    prompt = f"""Ticket Subject: {ticket['subject']}
Ticket Body: {ticket['body']}
Category: {classification['category']}
Priority: {classification['priority']}
"""

    response = client.messages.create(
        model=settings.MODEL,
        max_tokens=settings.MAX_TOKENS,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )

    text = response.content[0].text if response.content else "Thank you for contacting IT support."
    return {
        "greeting": "Hello,",
        "acknowledgment": f"We have received your ticket regarding: {ticket['subject']}",
        "initial_steps": text.split("\n"),
        "escalation_note": "This has been escalated to the appropriate team." if classification["priority"] in ["critical", "high"] else "",
        "expected_timeline": classification.get("estimated_resolution_hours", "4") + " hours",
        "closing": "Best regards,\nIT Support Team",
        "full_text": text,
    }
