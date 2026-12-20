# Plan: Spec 01 – Ticket priority

## Context
Ananya wants the most urgent tickets first. Spec `specs/01-priority.md` adds a `priority` (`low`/`medium`/`high`, default `medium`) to tickets, rejects bad values, and makes `list_open` sort high → medium → low, oldest first within a group. GH-1045 and GH-1042 are `high`; all others `medium`.

Constraint: CLAUDE.md says never edit `data/tickets.json`, but spec rule 5 needs sample priorities. So the sample priorities live in code, not in the JSON.

## Files to change

1. **`app/tickets.py`** (the only source file; all ticket/DB logic lives here)
   - Add `PRIORITIES = ("low", "medium", "high")` and `SAMPLE_PRIORITIES = {"GH-1045": "high", "GH-1042": "high"}`.
   - `create_tables`: add `priority TEXT NOT NULL DEFAULT 'medium'` column.
   - `add_ticket`: read `ticket.get("priority", "medium")`; if not in `PRIORITIES`, raise `ValueError(f"Invalid priority: {priority!r}")` (names the bad value) *before* the INSERT; include priority in the INSERT.
   - `load_sample`: pass each ticket to `add_ticket` with `priority` filled from `SAMPLE_PRIORITIES.get(id, "medium")` (copy the dict; JSON stays untouched).
   - `list_open`: `ORDER BY CASE priority WHEN 'high' THEN 0 WHEN 'medium' THEN 1 ELSE 2 END, created, id`; update docstring.

2. **`tests/test_priority.py`** (new; uses existing `conn` fixture from `tests/conftest.py`)
   - `test_new_ticket_defaults_to_medium` – add a ticket dict with no priority, `get_ticket(...)["priority"] == "medium"` (check 1).
   - `test_add_ticket_rejects_unknown_priority` – `priority="urgent"` → `pytest.raises(ValueError, match="urgent")` (check 2).
   - `test_list_open_puts_high_priority_first` – first two ids are `["GH-1045", "GH-1042"]` (check 3).
   - `test_list_open_orders_by_priority_then_age` – ranks are non-decreasing and `created` is ascending within each group (rule 4).
   - `test_sample_priorities` – GH-1045/GH-1042 high, e.g. GH-1041 medium (rule 5).

## Not changed
- `data/tickets.json` (forbidden), `app/cli.py`, `app/replies.py`, `app/routing.py`, `mcp_server/` (priority display and editing are out of scope; both call `list_open`, so they get the new order automatically).
- The 2 intentionally failing tests (`test_reply_starts_with_first_name`, `test_it_account_goes_to_it_desk`) stay failing.

## Heads-up
`data/helpdesk.db` (gitignored) already exists, and `connect()` only builds tables when the file is missing. So the real app DB will lack the `priority` column until it is deleted and regenerated. Tests use a temp DB and are unaffected. I can't run `rm` here, so you'd run `rm data/helpdesk.db` yourself. I won't add a migration (out of scope).

## Verification
- `python -m pytest -q` → new tests pass; only the 2 known failures remain (8 previously passing still pass).
- After deleting the DB: `python -m app.cli list` shows GH-1045 then GH-1042 first.
- One commit for the task, per CLAUDE.md.
