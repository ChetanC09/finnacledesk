# Requirement Verification Questions: Module 4

## Q1: Date comparison for the 30-day deadline (FIN-003)
When comparing the expense date against today's date, should the comparison be:
- A. Inclusive of both endpoints (expense_date at most 30 days before today, so day 0 through day 30 all pass) **[Recommended]**
- B. Exclusive of the endpoint (day 0 through day 29 pass, day 30 fails)
- C. Other (please describe)

**Why A:** The test shows expense on 2026-11-09 passes when today is 2026-12-09, which is exactly 30 days. This confirms inclusive counting.

[Answer]: A

---

## Q2: Vendor normalization for duplicate detection (FIN-008)
The test shows "CAFE AROMA" matches "Cafe  Aroma " (different case, extra spaces). Should normalization:
- A. Convert to uppercase and collapse all whitespace runs to single spaces, then compare **[Recommended]**
- B. Convert to lowercase and collapse whitespace
- C. Strip and case-fold only
- D. Other (please describe)

**Why A:** Uppercase is standard for normalized keys; collapsing whitespace handles the "  " in the test case.

[Answer]: A

---

## Q3: When a claim fails multiple rules
If a claim is both a duplicate (FIN-008) and past the deadline (FIN-003), which rule should `decided_by` report?
- A. FIN-008 (duplicate), because duplicates are checked last in the order **[Recommended]**
- B. FIN-003 (deadline), because it's checked before duplicates
- C. Both, in a list
- D. Other (please describe)

**Why A:** The test `test_a_duplicate_wins_over_the_deadline()` explicitly checks this: a claim that is both duplicate and past deadline should have `decided_by == "FIN-008"`.

[Answer]: A

---

## Q4: Check ordering and short-circuit behavior
Should the function:
- A. Check all three rules every time and report all results in the checks list, even if one fails **[Recommended]**
- B. Stop at the first failure and return immediately
- C. Other (please describe)

**Why A:** The return value includes a `checks` list with all three rules (FIN-001, FIN-003, FIN-008), and the tests verify all checks are present. This means we evaluate all three and return complete information for the UI or audit trail.

[Answer]: A

---

## Assumptions

1. **Date format in claims:** The `expense_date` in the claim dict and in `earlier_claims` is a string in "YYYY-MM-DD" format, which we'll parse to `datetime.date` for comparison.

2. **Empty or missing grade:** If `claim["grade"]` is an empty string or not in the meal_limit dict, the claim goes to manager review (the test `test_no_known_limit_for_the_grade_goes_to_the_manager()` confirms this).

3. **Decision priority:** When all three rules pass, return "approved" with "AUTO-001". When any rule fails and it's not a duplicate or deadline refusal, return "manager_review" with empty `decided_by`.

4. **Vendor field presence:** We assume `vendor` and `expense_date` are always present in both the claim and earlier_claims items.

5. **Amount is numeric:** The claim's `amount` is already a number (int or float), not a string.
