"""Run the help desk from the terminal.

python -m app.cli list            show every open ticket
python -m app.cli show GH-1041    show one ticket and its office
python -m app.cli reply GH-1041   print the drafted reply
python -m app.cli count           print how many tickets are open
"""

import sys

from app import tickets
from app.replies import draft_reply
from app.routing import office_for


def main(args):
    if not args:
        print(__doc__)
        return 1
    conn = tickets.connect()
    command = args[0]
    if command == "list":
        for t in tickets.list_open(conn):
            print(f"{t['id']}  {t['created']}  {t['topic']:<11} {t['name']}")
        return 0
    if command == "count":
        print(len(tickets.list_open(conn)))
        return 0
    if command in ("show", "reply") and len(args) == 2:
        ticket = tickets.get_ticket(conn, args[1])
        if ticket is None:
            print(f"No ticket with ID {args[1]}")
            return 1
        if command == "show":
            print(
                f"{ticket['id']} from {ticket['name']} on {ticket['created']} ({ticket['status']})"
            )
            print(f"Topic: {ticket['topic']}. Office: {office_for(ticket)}")
            print(ticket["message"])
        else:
            print(draft_reply(ticket))
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
