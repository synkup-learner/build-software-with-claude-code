"""Load, save and list help-desk tickets.

The tickets live in a SQLite file, data/helpdesk.db.
The first time the app runs, it copies data/tickets.json into that file.
"""

import json
import sqlite3
from pathlib import Path

from app import config

PRIORITIES = ("low", "medium", "high")
# Sample priorities live here because data/tickets.json must not change.
SAMPLE_PRIORITIES = {"GH-1045": "high", "GH-1042": "high"}


def connect(db_path=None):
    """Open the database. Create it from tickets.json if it doesn't exist yet."""
    path = Path(db_path or config.DB_PATH)
    is_new = not path.exists()
    conn = sqlite3.connect(path)
    # Rows behave like dictionaries: row["name"]
    conn.row_factory = sqlite3.Row
    if is_new:
        create_tables(conn)
        load_sample(conn)
    return conn


def create_tables(conn):
    conn.execute(
        """CREATE TABLE IF NOT EXISTS tickets (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            topic TEXT NOT NULL,
            message TEXT NOT NULL,
            created TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'open',
            priority TEXT NOT NULL DEFAULT 'medium'
        )"""
    )
    conn.commit()


def load_sample(conn, json_path=None):
    """Copy the sample tickets into the database."""
    path = Path(json_path or config.SAMPLE_TICKETS)
    for ticket in json.loads(path.read_text(encoding="utf-8")):
        ticket = dict(ticket)
        ticket.setdefault("priority", SAMPLE_PRIORITIES.get(ticket["id"], "medium"))
        add_ticket(conn, ticket)


def add_ticket(conn, ticket):
    priority = ticket.get("priority", "medium")
    if priority not in PRIORITIES:
        raise ValueError(f"Invalid priority: {priority!r}")
    conn.execute(
        "INSERT INTO tickets (id, name, topic, message, created, status, priority) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            ticket["id"],
            ticket["name"],
            ticket["topic"],
            ticket["message"],
            ticket["created"],
            ticket.get("status", "open"),
            priority,
        ),
    )
    conn.commit()


def get_ticket(conn, ticket_id):
    """Return one ticket as a dictionary, or None if the ID doesn't exist."""
    row = conn.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()
    return dict(row) if row else None


def list_open(conn):
    """Return every open ticket: high priority first, then medium, then low.

    Inside each priority group, the oldest ticket comes first.
    """
    rows = conn.execute(
        "SELECT * FROM tickets WHERE status = 'open' "
        "ORDER BY CASE priority WHEN 'high' THEN 0 WHEN 'medium' THEN 1 ELSE 2 END, "
        "created, id"
    ).fetchall()
    return [dict(row) for row in rows]


def close_ticket(conn, ticket_id):
    conn.execute("UPDATE tickets SET status = 'closed' WHERE id = ?", (ticket_id,))
    conn.commit()
