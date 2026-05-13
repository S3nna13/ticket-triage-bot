"""Ticket classification logic."""
import json
from typing import Optional

import anthropic

from .config import settings
from .schemas import SUBCATEGORIES, TAXONOMY

SYSTEM_PROMPT = """You are an IT ticket classifier. Analyze the ticket and return JSON with:
- category: one of [hardware, software, network, email_calendar, access_permissions, printing, vpn, mobile_device, account_management, other]
- subcategory: appropriate subcategory
- priority: one of [critical, high, medium, low]
- confidence: 0.0 to 1.0
- reasoning: brief explanation
- suggested_assignee_group: which team should handle this
- estimated_resolution_hours: estimated hours to resolve

Rules:
- critical: system down, multiple users affected, security incident
- high: single user completely blocked
- medium: degraded functionality
- low: question, enhancement, non-urgent request
- Be objective even if the user is frustrated or vague.
"""

client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)


def classify_ticket(subject: str, body: str, user_info: Optional[dict] = None) -> dict:
    """Classify a ticket using Claude."""
    context = f"Subject: {subject}\nBody: {body}"
    if user_info:
        context += f"\nUser: {user_info.get('name', 'Unknown')}, Dept: {user_info.get('department', 'Unknown')}"

    response = client.messages.create(
        model=settings.MODEL,
        max_tokens=settings.MAX_TOKENS,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": context}],
    )

    text = response.content[0].text if response.content else "{}"
    try:
        result = json.loads(text)
    except json.JSONDecodeError:
        # Fallback extraction
        result = {
            "category": "other",
            "subcategory": "general",
            "priority": "medium",
            "confidence": 0.5,
            "reasoning": "Failed to parse structured output",
            "suggested_assignee_group": "IT Helpdesk",
            "estimated_resolution_hours": 4,
        }
    return result
