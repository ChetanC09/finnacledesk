# Requirements: Module 4 — Decide a Claim in Code

## Goal
Implement `decide_claim()` in `claim_rules.py` to approve, refuse, or escalate an expense claim using three financial rules. The decision logic runs in pure Python with no AI calls, file access, or database queries, so it cannot be fooled by text on a receipt and is easy to test.

## Functional Requirements

### FR1: Apply FIN-001 meal limit by grade
The function checks the claim amount against the meal limit for the employee's grade (from `rules["meal_limit"]`). A claim at or under the limit passes. A claim over the limit, or a grade with no known limit, goes to manager review.

**Test:** `test_exactly_at_the_meal_limit_passes()` checks ₹2500 for grade 3 passes; `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval()` checks ₹2501 goes to manager review.

### FR2: Apply FIN-003 deadline (30 days)
The function compares the expense date against today's date. A claim at most 30 days old passes (day 0 through day 30, inclusive). A claim 31 or more days old is refused with `decided_by == "FIN-003"`. Dates are compared as `datetime.date` objects, never as text.

**Test:** `test_thirty_days_old_passes()` checks day 30 passes; `test_thirty_one_days_old_is_refused_by_fin_003()` checks day 31 is refused.

### FR3: Apply FIN-008 duplicate detection
The function builds a set of (normalized_vendor, date) pairs once from `earlier_claims`. Vendors are normalized by converting to uppercase and collapsing runs of whitespace to single spaces. If the current claim's (vendor, date) is in the set, the claim is refused with `decided_by == "FIN-008"`.

**Test:** `test_a_duplicate_is_refused_by_fin_008()` checks "Cafe  Aroma " on 2026-12-07 matches earlier "CAFE AROMA" on the same date; `test_same_vendor_on_another_day_is_not_a_duplicate()` checks different dates don't match.

### FR4: Return complete decision with checks
The function evaluates all three rules and returns a dict with `decision` ("approved", "refused", or "manager_review"), `decided_by` (rule ID or empty string), and `checks` (a list of three check dicts, one per rule). Each check records `rule_id`, `name`, `checked` (what was compared), and `passed` (boolean).

**Test:** `test_a_claim_that_passes_all_three_rules_is_approved()` checks all fields are present and correct; `test_each_check_says_what_was_compared()` verifies the `checked` field is not empty.

### FR5: Decision logic priority
- If the claim is a duplicate (FIN-008 fails), refuse it with `decided_by == "FIN-008"`, even if other rules also fail.
- Otherwise, if the claim is past the deadline (FIN-003 fails), refuse it with `decided_by == "FIN-003"`.
- Otherwise, if all three rules pass, approve it with `decided_by == "AUTO-001"`.
- Otherwise (FIN-001 fails: over limit or unknown grade), send to manager review with `decided_by == ""`.

**Test:** `test_a_duplicate_wins_over_the_deadline()` checks a claim that is both duplicate and late is refused with FIN-008.

## Guardrails

**G1: No side effects**  
`decide_claim()` is a pure function: it reads only its arguments and returns a value. It makes no AI calls, reads no files, queries no database, and reads no clock. This design makes the function impossible to fool with prompt injection or poisoned data, and makes it trivial to test with any inputs.

**Enforcement:** The function signature accepts all needed data as arguments. Tests in `test_module4.py` run with no environment setup (no `.env`, no database, no network).

**G2: Fail safe to manager review**  
Any case that is not clearly approvable goes to "manager_review", never to "approved". Examples: amount over the limit, grade not in the meal limit dict, missing data.

**Enforcement:** The decision logic uses explicit conditions for approval (all three rules pass) and refusal (duplicate or deadline). Everything else defaults to manager review.

**G3: Code decides, not AI**  
The three financial rules are implemented in Python logic. The AI (Gemini) only reads the receipt text; it has no role in the approve/refuse/escalate decision.

**Enforcement:** `decide_claim()` is called by `claim_decision.py` after the receipt has been read. The AI's role ends before this function runs.

## How Requirements Will Be Tested

1. **Unit tests:** `uv run pytest tests/test_module4.py` (11 locked tests covering all three rules, edge cases, and return value shape).
2. **Integration test:** `uv run ask.py --receipt receipts/RC-14.png --as E012` reads a receipt, then `uv run ask.py "Yes, file it" --as E012` files it and shows "Approved automatically (AUTO-001)".
3. **Regression:** `uv run pytest` passes all earlier module tests.
4. **Style and structure:** `uv run check.py` passes every line (no style violations, no unapproved AI calls or file access).
