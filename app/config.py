"""Settings for the help-desk app."""

from pathlib import Path

# The folder that holds app/, data/ and tests/
ROOT = Path(__file__).resolve().parent.parent

DB_PATH = ROOT / "data" / "helpdesk.db"
SAMPLE_TICKETS = ROOT / "data" / "tickets.json"

# Longest reply, in words, that draft_reply may return
REPLY_WORD_LIMIT = 20
