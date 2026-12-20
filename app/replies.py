"""Fill the reply templates that the help desk sends to students."""

from app import config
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


def limit_words(text, limit):
    """Cut text at the end of the last full sentence that fits in limit words.

    The first sentence holds the ticket ID, so it always stays, even if it
    is longer than the limit.
    """
    if len(text.split()) <= limit:
        return text
    sentences = text.split(". ")
    kept = [sentences[0]]
    words = len(sentences[0].split())
    for sentence in sentences[1:]:
        words += len(sentence.split())
        if words > limit:
            break
        kept.append(sentence)
    result = ". ".join(kept)
    return result if result.endswith(".") else result + "."


def draft_reply(ticket):
    """Return the reply text for one ticket."""
    office = office_for(ticket)
    full = f"Dear {first_name(ticket)}, thank you for ticket {ticket['id']}. {TEMPLATES[office]}"
    return limit_words(full, config.REPLY_WORD_LIMIT)
