# Greenhill College help desk

A small Python app. It stores tickets in SQLite, picks an office for each ticket and drafts a reply.

## Commands

- Run the tests: `python -m pytest -q`
- Run the app: `python -m app.cli list`, `python -m app.cli show GH-1041`, `python -m app.cli reply GH-1041`

## Where things live

- Topic to office: `OFFICES` in `app/routing.py`
- Reply templates: `TEMPLATES` in `app/replies.py`
- Tickets and the database: `app/tickets.py`
- Feature specs: `specs/`

## Rules

- Change only the files the task names. Ask before you touch any other file.
- Never edit `data/tickets.json`. It is the sample data.
- Keep each change small: one task, one commit.
- Two tests fail on purpose in the starter kit. Don't fix them unless the task says so.
- Settings live in `app/config.py`. Read numbers such as limits from there. Don't write them into other files.
