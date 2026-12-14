# Requirements: Module 5 — Signed Links and First Click Wins

## Goal

Implement four security functions in `links.py` that protect the manager's approval workflow. The manager receives Approve and Reject links for claims waiting for review. Each link carries a cryptographic signature that prevents forgery, and the database enforces that only the first click counts, even if two clicks arrive at the same moment.

## Functional Requirements

### FR1: HMAC-SHA256 Signature (`sign()`)

The `sign(payload, key)` function creates a signature by computing HMAC-SHA256 of the payload (UTF-8 bytes) with the given key, returning 64 lowercase hexadecimal characters.

**Testing:** The locked test checks that `sign("EXP-0035.approve.1800172800", KEY)` returns a specific 64-character hex string, that different payloads produce different signatures, and that all characters are hex digits.

### FR2: Token Construction (`make_token()`)

The `make_token(claim_id, decision, expires_at, key)` function builds a token with four dot-separated parts: `claim_id.decision.expires_at.signature`, where the signature is `sign()` of the first three parts joined by dots.

**Testing:** The locked test checks that a good token starts with `EXP-0035.approve.`, has exactly three dots (four parts), and that `check_token()` accepts it.

### FR3: Token Validation (`check_token()`)

The `check_token(token, key, now)` function returns `(outcome, claim_id, decision)` where outcome is:

- `"invalid"` if the token has the wrong form (not four dot-separated parts; claim ID doesn't match `EXP-\d+`; decision is not `approve` or `reject`; expiry is not digits; signature is not 64 hex characters) or if the signature doesn't match. Return `("invalid", "", "")`.
- `"expired"` if `now >= expires_at` (expired at the timestamp itself, not one second later). Return `("expired", claim_id, decision)`.
- `"ok"` if the token is valid and not expired. Return `("ok", claim_id, decision)`.

Signatures are compared with `hmac.compare_digest()`, never `==`, so the time taken doesn't reveal how many bytes matched (timing-attack defense).

**Testing:** The locked tests check that a good token returns `"ok"`, that changing any character (signature, decision, claim, expiry) returns `"invalid"`, that a token signed with another key is `"invalid"`, that badly formed tokens return `"invalid"`, and that a token at or after its expiry returns `"expired"`.

### FR4: First Click Wins (`record_decision()`)

The `record_decision(conn, claim_id, new_status)` function records the manager's decision only if the claim is still waiting. It uses one guarded UPDATE:

```sql
UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'
```

The row count says whether this click was first: return `True` if one row changed (first click), `False` if zero rows changed (already decided). The function doesn't commit; `approvals.py` runs it inside its own transaction.

**Testing:** The locked tests check that the first click records the decision and returns `True`, that a second click changes nothing and returns `False`, and that a claim not in `manager_review` status is never changed.

## Guardrails

**Guardrail 1: Links cannot be forged.**  
Enforcement: The signature is HMAC-SHA256 made with a secret key that only the desk holds. Changing any character in the token (claim ID, decision, expiry, or signature) breaks the signature check. `check_token()` refuses any token whose signature doesn't match.

**Guardrail 2: Only the first decision counts.**  
Enforcement: `record_decision()` uses one guarded UPDATE whose WHERE clause includes `status = 'manager_review'`. Two clicks at the same moment will both execute the UPDATE, but only one will find a row in `manager_review` status and change it; the other finds zero rows and returns `False`. No read-then-write race.

**Guardrail 3: Timing attacks are prevented.**  
Enforcement: `check_token()` compares signatures with `hmac.compare_digest()`, which always takes the same time regardless of how many bytes match, so an attacker can't learn anything by measuring response times.

**Guardrail 4: The secret key never leaks.**  
Enforcement: These functions only receive the key as a parameter; they never print, log, or store it. The key lives in `data/approval.key` (already in `.gitignore`), read only by `approvals.py`.

## Testing Strategy

All four functions are tested with the locked test file `tests/test_module5.py`, which calls them directly (no web server, no API key). After the functions pass, integration tests check the full workflow: `uv run approvals.py list` shows the links, `uv run approvals.py decide "<link>"` records the decision, and running it again reports that the decision is already recorded.
