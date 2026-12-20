# Build Software with Claude Code: starter kit

This is the starter project for synkup's plan "Build Software with Claude Code".
You work on it with Claude Code in every chapter.

The app is a small help desk for Greenhill College, a made-up college. Ananya Rao, a made-up student-services coordinator, uses it to sort student tickets.
The app stores tickets, picks the office for each one and drafts a reply. It calls no AI model.

## What you need

1. A laptop with Windows 10 or 11, macOS 13 or later, or Linux, and 4 GB of memory or more.
2. Git and Python 3.10 or later.
3. A paid Claude plan that includes Claude Code, such as Pro.

No laptop install allowed? Read `CODESPACE.md`.

## Set up on your laptop

1. Clone the kit:

   ```
   git clone https://github.com/SYNKCAMP/build-software-with-claude-code.git
   cd build-software-with-claude-code
   ```

2. Create a virtual environment and install the packages:

   ```
   python -m venv .venv
   source .venv/bin/activate        # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Run the tests:

   ```
   python -m pytest -q
   ```

   You see `2 failed, 8 passed`. That's expected. Chapter 11 fixes them.

## What's inside

| Path | What it holds |
|---|---|
| `app/tickets.py` | Load, save and list tickets in `data/helpdesk.db` |
| `app/offices.py` | The topic-to-office table and the reply templates |
| `app/routing.py` | Pick the office for a ticket |
| `app/replies.py` | Fill the reply templates |
| `app/cli.py` | Run the app: `python -m app.cli list`, `python -m app.cli show GH-1041`, `python -m app.cli reply GH-1041`, `python -m app.cli count`. `show` and `reply` need a ticket ID, such as GH-1041. |
| `app/config.py` | Settings, such as the database path |
| `data/tickets.json` | The 12 sample tickets, GH-1041 to GH-1052. Every student is made up. |
| `tests/` | The pytest tests. 2 fail on purpose. |
| `specs/` | 3 feature specs: priority, reply word limit and duplicate check |
| `mcp_server/tickets_server.py` | An MCP server that lets Claude Code read tickets (chapter 16) |
| `hooks/format_file.py` | A hook that formats Python files after Claude Code edits them (chapter 15) |
| `REVIEW_CHECKLIST.md` | The checks to run before you commit |
| `checkpoint.py` | Stuck? Run `python checkpoint.py 9` to copy in the end of chapter 9, then go on. |

## Undo a change

1. Run `git status` to see what changed.
2. Run `git restore .` to undo edits and bring back deleted files.
3. Run `git clean -n` to list new files. Run `git clean -f` to delete them.

These commands lose any change you haven't committed.

We add two more folders before the course opens: `chapters/` (steps and screenshots for each chapter) and `checkpoints/` (the project at the end of each chapter).
