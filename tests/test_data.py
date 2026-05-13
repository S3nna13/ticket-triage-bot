"""Validate sample tickets."""
import json
from pathlib import Path


def test_sample_tickets_format():
    path = Path(__file__).parent.parent / "data" / "sample_tickets.json"
    data = json.loads(path.read_text())
    assert len(data) == 30
    for ticket in data:
        assert "subject" in ticket
        assert "body" in ticket
        assert "expected_category" in ticket
        assert "expected_priority" in ticket
