from app import tickets
from app.replies import draft_reply


def test_reply_names_the_ticket(conn):
    reply = draft_reply(tickets.get_ticket(conn, "GH-1045"))
    assert "GH-1045" in reply


def test_reply_uses_the_office_template(conn):
    reply = draft_reply(tickets.get_ticket(conn, "GH-1045"))
    assert "warden's desk" in reply


def test_reply_starts_with_first_name(conn):
    reply = draft_reply(tickets.get_ticket(conn, "GH-1041"))
    assert reply.startswith("Dear Rohan,")
