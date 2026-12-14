# Code Generation Plan: Module 5

## Implementation Steps

### Step 1: Import required modules
- [x] Add imports for `hmac`, `hashlib`, and `re` at the top of `links.py`
- [x] Keep the existing `import sqlite3` and module docstring

### Step 2: Implement `sign(payload, key)`
- [x] Convert payload string to UTF-8 bytes
- [x] Compute HMAC-SHA256 using `hmac.new(key, payload_bytes, hashlib.sha256)`
- [x] Return the hexdigest (64 lowercase hex characters)

### Step 3: Implement `make_token(claim_id, decision, expires_at, key)`
- [x] Build the payload: join claim_id, decision, and expires_at with dots
- [x] Call `sign(payload, key)` to get the signature
- [x] Return payload + "." + signature (four dot-separated parts)

### Step 4: Implement `check_token(token, key, now)` — Part A: Parse and validate form
- [x] Strip whitespace from token
- [x] Split by dots; check for exactly 4 parts (return `("invalid", "", "")` if wrong)
- [x] Extract claim_id, decision, expires_str, signature_given
- [x] Validate claim_id matches pattern `EXP-\d+` using regex (invalid if not)
- [x] Validate decision is exactly "approve" or "reject" (invalid if not)
- [x] Validate expires_str is all digits (invalid if not)
- [x] Validate signature_given is exactly 64 hex characters `[0-9a-f]{64}` (invalid if not)

### Step 5: Implement `check_token(token, key, now)` — Part B: Check signature
- [x] Rebuild the payload: claim_id + "." + decision + "." + expires_str
- [x] Compute the expected signature: `sign(payload, key)`
- [x] Compare with `hmac.compare_digest(signature_given, expected)` (never `==`)
- [x] Add comment: "timing-attack defense: compare_digest takes constant time"
- [x] Return `("invalid", "", "")` if signatures don't match

### Step 6: Implement `check_token(token, key, now)` — Part C: Check expiry
- [x] Convert expires_str to int: `expires_at = int(expires_str)`
- [x] Check if `now >= expires_at` (expired at the timestamp itself, not one second later)
- [x] Add comment: "expired at expires_at itself, not one second later"
- [x] Return `("expired", claim_id, decision)` if expired
- [x] Return `("ok", claim_id, decision)` if all checks pass

### Step 7: Implement `record_decision(conn, claim_id, new_status)`
- [x] Execute guarded UPDATE: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
- [x] Pass parameters: `(new_status, claim_id)`
- [x] Get the row count: `cursor.rowcount`
- [x] Return `True` if rowcount == 1 (first click), `False` if rowcount == 0 (already decided)
- [x] Let any database exceptions propagate (caller owns the transaction)

### Step 8: Verify all docstrings are preserved
- [x] Check that module docstring and all four function docstrings remain unchanged

### Step 9: Final review
- [x] Confirm `hmac.compare_digest` is used (not `==`)
- [x] Confirm `record_decision` doesn't commit
- [x] Confirm no logging, printing, or key exposure
- [x] Confirm only `links.py` changed
