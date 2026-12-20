# Plan: Spec 02, reply word limit

## Context
Ananya wants drafted replies short enough to read on a phone. Spec `specs/02-reply-word-limit.md` adds a `REPLY_WORD_LIMIT` setting (20) and makes `draft_reply` cut any longer reply at the end of the last full sentence that fits, keeping the ticket ID.

Baseline: `python -m pytest -q` gives 2 failed, 8 passed. Both failures are the intentional ones. Currently GH-1045 and GH-1052 (Hostel) have 23 words. The others are 18 to 20.

## Files to change
1. `app/config.py`: add `REPLY_WORD_LIMIT = 20`. CLAUDE.md says limits are read from config and not written into other files (rule 1 of the spec).
2. `app/replies.py`: in `draft_reply`, build the full reply as today, then pass it through a small helper, e.g. `limit_words(text, limit)`. The helper reads `config.REPLY_WORD_LIMIT` at call time (`from app import config`, not `from ... import REPLY_WORD_LIMIT`) so tests can monkeypatch it to 12.
3. `tests/test_word_limit.py` (new): the tests listed below.

No other files change. `data/tickets.json`, `app/routing.py` and `tests/test_*.py` stay untouched.

## Helper logic
- If `len(text.split()) <= limit`, return the text unchanged (check 3).
- Otherwise split into sentences at `. ` boundaries. Note "GH-1045" and "Dear Rohan," contain no full stops, so a simple split on `". "` is safe for the current templates. Keep whole sentences while the running word count stays within the limit, and end with a full stop.
- The first sentence is "Dear X, thank you for ticket GH-NNNN." (about 8 words), so it carries the ID and always fits at limit 12. If even the first sentence exceeds the limit, return it whole. Rule 4 outranks rule 2 here. This is an edge case and is not reachable with the sample data.

Worked example, GH-1045:
- limit 20: "Dear Rohan, thank you for ticket GH-1045." (7 words) fits, and the second sentence would make 23. The result is the first sentence only.
- limit 12: same result, ends with a full stop and holds "GH-1045".

## Tests (`tests/test_word_limit.py`)
- Limit 20: no reply for the sample tickets is longer than 20 words.
- Limit 12: the GH-1045 reply ends with ".", contains "GH-1045", and each of its sentences appears in the full reply.
- A short reply (e.g. GH-1041 at 20 words) equals the reply with the limit set very high.
- The limit is read from `config.REPLY_WORD_LIMIT` (monkeypatch it).

## Issue to confirm
Two of the 12 sample tickets (GH-1043, GH-1050) have topic `"IT account"`, but `OFFICES` has `"IT Account"`. `draft_reply` raises `KeyError` for them. This is the intentional failing routing test (`test_it_account_goes_to_it_desk`), and CLAUDE.md says not to fix it. So the "all 12 sample tickets" check cannot pass as written. Recommendation: the all-tickets test loops over the tickets that route, and skips the two with `KeyError` and a comment pointing to chapter 11. Another option is to patch their topic in the test only. I would not touch routing or the data.

## Verification
- `python -m pytest tests/test_word_limit.py -q`: all new tests pass.
- `python -m pytest -q`: only the 2 intentional failures remain (`test_reply_starts_with_first_name` and `test_it_account_goes_to_it_desk`), with the 8 earlier tests still passing.
- `python -m app.cli reply GH-1045` prints the shortened reply.
- `git diff --stat` shows only the 3 files above. Commit as one change.
