# Execution Plan: Module 5

## Files to Change

### 1. `links.py`
The only file I will change. I'll implement four functions:

- `sign(payload, key)` — HMAC-SHA256 signature as 64 hex characters
- `make_token(claim_id, decision, expires_at, key)` — build the four-part token
- `check_token(token, key, now)` — validate form, signature, and expiry
- `record_decision(conn, claim_id, new_status)` — guarded UPDATE for first-click-wins

Each function already has its docstring describing the contract. I'll add implementation only, preserving all docstrings and the module docstring.

## Tests to Run

After implementing the functions, I'll run these tests in order:

1. **`uv run pytest tests/test_module5.py`** — the locked tests for the four functions (11 tests)
2. **`uv run pytest`** — all tests including earlier modules (should stay green)
3. **`uv run approvals.py list`** — show waiting claims with Approve/Reject links
4. **`uv run approvals.py decide "<approve_link>"`** — record decision (first time: "Decision recorded: approved")
5. **`uv run approvals.py decide "<approve_link>"`** — same link again (second time: "Decision already recorded")
6. **`uv run check.py`** — code quality checks (line length, imports, etc.)

If RC-10 is not waiting (because it was already decided in an earlier test), I'll quote the output from when it was decided. If no claim has ever been waiting, I'll file RC-10 first.

## What I Will Not Do

- Change any given files (`approvals.py`, `approval_pages.py`, `tests/test_module5.py`)
- Add logging or printing to `links.py` (the functions are silent; callers log)
- Add database commits to `record_decision()` (the caller manages transactions)
- Create the secret key or `.gitignore` entry (already done by `approvals.py`)
- Build a web UI for manager approvals (already exists in `approval_pages.py`)
- Add extra validation beyond what the docstrings require (the caller validates inputs)
