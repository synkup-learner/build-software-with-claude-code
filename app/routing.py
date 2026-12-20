"""Pick the office that handles a ticket."""

from app.offices import OFFICES


def office_for(ticket):
    """Return the office for a ticket, from its topic."""
    return OFFICES[ticket["topic"]]
