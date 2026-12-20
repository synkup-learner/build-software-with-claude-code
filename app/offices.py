"""Office data: which office handles each topic, and the reply templates."""

# Each topic on the help-desk form goes to one office.
OFFICES = {
    "Fees": "Accounts",
    "Exams": "Exam cell",
    "IT account": "IT desk",
    "Hostel": "Hostel warden",
    "Other": "Student services",
}

TEMPLATES = {
    "Accounts": "The Accounts office has your request. They check payments within 3 working days.",
    "Exam cell": "The Exam cell has your request. They reply before your exam date.",
    "IT desk": "Never share your password or OTP with anyone. The IT desk has your request.",
    "Hostel warden": "For water or power problems, call the warden's desk now. The hostel warden has your request.",
    "Student services": "Student services has your request. They reply within 2 working days.",
}
