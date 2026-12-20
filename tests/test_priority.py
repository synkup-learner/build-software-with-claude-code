import pytest

from app import tickets


def _new(**extra):
    return {
        "id": "GH-9999",
        "name": "Test Student",
        "topic": "other",
        "message": "Hello",
        "created": "2026-12-01",
        **extra,
    }


def test_new_ticket_defaults_to_medium(conn):
    tickets.add_ticket(conn, _new())
    assert tickets.get_ticket(conn, "GH-9999")["priority"] == "medium"


def test_add_ticket_rejects_unknown_priority(conn):
    with pytest.raises(ValueError, match="urgent"):
        tickets.add_ticket(conn, _new(priority="urgent"))


def test_list_open_puts_high_priority_first(conn):
    ids = [t["id"] for t in tickets.list_open(conn)]
    assert ids[:2] == ["GH-1045", "GH-1042"]
