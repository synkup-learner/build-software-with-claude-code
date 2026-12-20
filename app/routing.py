"""Pick the office that handles a ticket."""

# Each topic on the help-desk form goes to one office.
OFFICES = {
    "Fees": "Accounts",
    "Exams": "Exam cell",
    "IT account": "IT desk",
    "Hostel": "Hostel warden",
    "Other": "Student services",
}


def office_for(ticket):
    """Return the office for a ticket, from its topic."""
    return OFFICES[ticket["topic"]]
