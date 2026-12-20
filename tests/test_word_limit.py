"""Tests for specs/02-reply-word-limit.md (acceptance checks 1 to 3).

IT account tickets are left out and the name at the start of a reply is not
checked, because two starter bugs are fixed in a later task.
"""

import re

import pytest

from app import config, tickets
from app.replies import draft_reply


def _set_limit(monkeypatch, limit):
    # raising=False: the setting may not exist yet before the feature is built
    monkeypatch.setattr(config, "REPLY_WORD_LIMIT", limit, raising=False)


def _sample_tickets(conn):
    rows = conn.execute("SELECT id FROM tickets ORDER BY id").fetchall()
    found = [tickets.get_ticket(conn, row["id"]) for row in rows]
    assert len(found) == 12
    return [t for t in found if t["topic"] != "IT account"]


def _sentences(text):
    return [s for s in re.split(r"(?<=\.)\s+", text.strip()) if s]


def test_no_reply_is_longer_than_20_words(conn, monkeypatch):
    _set_limit(monkeypatch, 20)
    for ticket in _sample_tickets(conn):
        reply = draft_reply(ticket)
        assert len(reply.split()) <= 20, f"{ticket['id']}: {reply!r}"


def test_cut_reply_keeps_whole_sentences_and_ticket_id(conn, monkeypatch):
    ticket = tickets.get_ticket(conn, "GH-1045")
    _set_limit(monkeypatch, 1000)
    full_sentences = _sentences(draft_reply(ticket))

    _set_limit(monkeypatch, 12)
    reply = draft_reply(ticket)

    assert reply.endswith(".")
    assert "GH-1045" in reply
    assert len(reply.split()) <= 12
    for sentence in _sentences(reply):
        assert sentence in full_sentences


def test_short_reply_does_not_change(conn, monkeypatch):
    changed_any = False
    for ticket in _sample_tickets(conn):
        _set_limit(monkeypatch, 1000)
        full = draft_reply(ticket)
        if len(full.split()) > 20:
            continue
        changed_any = True
        _set_limit(monkeypatch, 20)
        assert draft_reply(ticket) == full, ticket["id"]
    assert changed_any, "no sample reply was short enough to test"
