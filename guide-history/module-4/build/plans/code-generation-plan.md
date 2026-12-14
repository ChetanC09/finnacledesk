# Code Generation Plan: Module 4

## File: `claim_rules.py`

### Step 1: Import datetime.date
- [x] Add `from datetime import date` at the top (already present, verify it's there).

### Step 2: Parse the expense date
- [x] Convert `claim["expense_date"]` from string "YYYY-MM-DD" to `datetime.date` object using `date.fromisoformat()`.

### Step 3: Build the duplicate detection set
- [x] Create a helper function `_normalize_vendor(vendor: str) -> str` that converts to uppercase and collapses whitespace runs to single spaces using `" ".join(vendor.split())`.
- [x] Build a set of `(normalized_vendor, expense_date)` tuples from `earlier_claims`: `{(_normalize_vendor(c["vendor"]), c["expense_date"]) for c in earlier_claims}`.

### Step 4: Check FIN-001 (meal limit by grade)
- [x] Look up `claim["grade"]` in `rules["meal_limit"]`.
- [x] If the grade exists in the dict and `claim["amount"] <= limit`, the check passes.
- [x] If the grade doesn't exist or is empty string, the check fails.
- [x] Build the check dict: `{"rule_id": "FIN-001", "name": "Meal limit for grade", "checked": "<amount> against <limit> for grade <grade>", "passed": <bool>}`.

### Step 5: Check FIN-003 (30-day deadline)
- [x] Calculate `age_days = (today - expense_date).days`.
- [x] If `age_days <= rules["max_age_days"]` (which is 30), the check passes.
- [x] Build the check dict: `{"rule_id": "FIN-003", "name": "Within 30-day deadline", "checked": "<age_days> days old, limit <max_age_days>", "passed": <bool>}`.

### Step 6: Check FIN-008 (duplicate detection)
- [x] Normalize the current claim's vendor.
- [x] Check if `(normalized_vendor, claim["expense_date"])` is in the duplicate set.
- [x] If found in the set, the check fails (duplicate).
- [x] Build the check dict: `{"rule_id": "FIN-008", "name": "Not a duplicate", "checked": "Checked against <N> earlier claims", "passed": <bool>}`.

### Step 7: Determine decision and decided_by
- [x] If FIN-008 failed (duplicate), set `decision = "refused"` and `decided_by = "FIN-008"`.
- [x] Else if FIN-003 failed (past deadline), set `decision = "refused"` and `decided_by = "FIN-003"`.
- [x] Else if all three checks passed, set `decision = "approved"` and `decided_by = "AUTO-001"`.
- [x] Else (FIN-001 failed: over limit or unknown grade), set `decision = "manager_review"` and `decided_by = ""`.

### Step 8: Return the result dict
- [x] Return `{"decision": decision, "decided_by": decided_by, "checks": [check1, check2, check3]}`.

### Step 9: Remove the NotImplementedError
- [x] Delete the line `raise NotImplementedError("Module 4: fill in decide_claim()")`.
