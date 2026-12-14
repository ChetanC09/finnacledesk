# Requirement Verification Questions: Module 5

Please answer each question by filling in the `[Answer]:` line below it.

---

## Question 1: Signature comparison method

The docstring says to use `hmac.compare_digest()` instead of `==` when comparing signatures. This is a timing-attack defense: `==` might stop comparing at the first different byte, and an attacker could measure how long the check takes to learn how many bytes matched. `compare_digest()` always takes the same time.

Should I add a code comment explaining why we use `compare_digest()`?

A. Yes, add a short comment so the student understands why (recommended)  
B. No, the docstring is enough  
C. Add a longer explanation with an example  
D. Other (please describe)

**Recommendation:** A — a one-line comment next to the comparison helps the student remember the reason when they read the code later.

[Answer]:

---

## Question 2: Token parsing validation

When `check_token()` parses a token, it needs to check that all parts match the expected form: claim ID looks like `EXP-0035`, decision is `approve` or `reject`, expiry is digits, signature is 64 hex characters. If any part is wrong, return `("invalid", "", "")`.

Should I validate each part separately with clear variable names, or combine checks for brevity?

A. Validate separately: easier to read and debug (recommended)  
B. Combine checks: shorter code  
C. Use a regex match for the whole token  
D. Other (please describe)

**Recommendation:** A — separate validation steps make it clear what each rule checks.

[Answer]:

---

## Question 3: Expiry boundary check

A token is expired if `now >= expires_at` (the docstring says "now is at or after the expiry"). This means a token expires exactly at its timestamp, not one second later.

Should I add a test comment or assertion to confirm this boundary behavior?

A. Yes, add a comment showing the boundary case (recommended)  
B. No, the code is clear  
C. Add an assertion  
D. Other (please describe)

**Recommendation:** A — a comment like `# expired at expires_at itself, not one second later` documents the exact boundary.

[Answer]:

---

## Question 4: Database error handling in record_decision()

`record_decision()` runs inside a transaction that `approvals.py` manages. If the UPDATE fails (database locked, constraint violation), should the function catch the exception or let it propagate?

A. Let it propagate: the caller owns the transaction and should decide (recommended)  
B. Catch and log it  
C. Catch and return False  
D. Other (please describe)

**Recommendation:** A — the docstring says the function doesn't commit, so it shouldn't decide how to handle errors either.

[Answer]:

---

## Assumptions

1. The key is always 32 bytes (the locked tests use `KEY = b"k" * 32`, and `approvals.py` creates 32 random bytes).
2. Claim IDs always match the pattern `EXP-` followed by digits (the locked tests use `EXP-0035`).
3. The signature is always lowercase hex (the test checks this, and `hashlib.hexdigest()` returns lowercase).
4. `record_decision()` doesn't validate that `new_status` is a valid status value; the caller ensures that.
5. The token format is exactly four dot-separated parts (claim_id.decision.expiry.signature), no more, no less.
