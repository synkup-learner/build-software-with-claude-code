"""Fill the reply templates that the help desk sends to students."""

from app.routing import office_for

TEMPLATES = {
    "Accounts": "The Accounts office has your request. They check payments within 3 working days.",
    "Exam cell": "The Exam cell has your request. They reply before your exam date.",
    "IT desk": "Never share your password or OTP with anyone. The IT desk has your request.",
    "Hostel warden": "For water or power problems, call the warden's desk now. The hostel warden has your request.",
    "Student services": "Student services has your request. They reply within 2 working days.",
}


def first_name(ticket):
    # "Rohan Mehta" -> "Rohan"
    return ticket["name"].split()[-1]


def draft_reply(ticket):
    """Return the reply text for one ticket."""
    office = office_for(ticket)
    return f"Dear {first_name(ticket)}, thank you for ticket {ticket['id']}. {TEMPLATES[office]}"
