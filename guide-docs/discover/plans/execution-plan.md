# Execution Plan: Module 4

## Files to Change

### 1. `claim_rules.py`
**Current state:** Contains the empty `decide_claim()` function with a docstring contract.  
**Changes:** Fill in the function body with:
- Parse the expense date string to `datetime.date` for comparison with `today`.
- Check FIN-001: look up the grade in `rules["meal_limit"]`; if found and amount is at or under the limit, the check passes.
- Check FIN-003: calculate days between expense_date and today; if 30 or fewer, the check passes.
- Check FIN-008: build a set of (normalized_vendor, date) tuples from `earlier_claims` where normalized_vendor is uppercase with collapsed whitespace; if the current claim's normalized (vendor, date) is in the set, the check fails (duplicate found).
- Build the `checks` list with three entries, one per rule.
- Determine `decision` and `decided_by` based on which checks passed: duplicate → refused (FIN-008), late → refused (FIN-003), all pass → approved (AUTO-001), otherwise → manager_review.
- Return the dict.

**Why this file:** This is the only application code file the module asks us to change. The docstring defines the contract; we implement it.

## Tests to Run

### Unit tests
- `uv run pytest tests/test_module4.py`: the 11 locked tests that cover all three rules, edge cases (exactly at limit, exactly 30 days, normalized vendor matching), and the return value structure.

### Integration test
- `uv run ask.py --receipt receipts/RC-14.png --as E012` to read a receipt and show the extracted data.
- `uv run ask.py "Yes, file it" --as E012` to confirm and file the claim, which triggers `decide_claim()`. Expected output includes "Approved automatically (AUTO-001)".

### Regression
- `uv run pytest`: all tests from earlier modules must still pass.

### Code quality
- `uv run check.py`: style, structure, and guardrail checks (no unapproved AI calls, no file access in pure functions).

## What We Will Not Do

- **Not changing the given files:** `claim_decision.py`, `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`, and `tests/test_module4.py` are given and work correctly. We use them as-is.
- **Not adding user stories:** The module prompt does not ask for user stories, so we skip that stage.
- **Not adding UI changes:** The chat page already handles receipt reading and the confirm/cancel flow. This module only fills in the decision logic.
- **Not adding extra validation:** Input validation (checking for missing fields, non-numeric amounts) is handled by the caller in `claim_decision.py`. `decide_claim()` can assume its inputs are well-formed.
- **Not optimizing beyond the requirement:** The duplicate detection uses a set for O(1) lookup as required; we won't add caching, database indexes, or other optimizations not asked for.

## Work Units

This module has **one unit of work**: implement `decide_claim()` in `claim_rules.py`. The function is about 40-50 lines including the checks list construction and decision logic.
