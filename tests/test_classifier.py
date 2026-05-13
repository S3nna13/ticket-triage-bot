"""Tests for classifier."""
import json
from unittest.mock import patch

from app.classifier import classify_ticket


def test_classify_ticket_structure():
    with patch("app.classifier.client") as mock_client:
        mock_client.messages.create.return_value.content = [type("obj", (object,), {"text": json.dumps({"category": "hardware", "subcategory": "laptop", "priority": "high", "confidence": 0.9, "reasoning": "test", "suggested_assignee_group": "IT", "estimated_resolution_hours": 2})})]
        result = classify_ticket("Laptop broken", "Won't turn on")
        assert result["category"] == "hardware"
        assert "priority" in result
