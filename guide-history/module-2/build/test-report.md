# Test Report: Module 2

## Summary
All tests passed. The three functions (`split_into_rules`, `search`, `found_rule_ids`) work correctly with the handbook, Chroma index, and Gemini embeddings.

## Test Results

### 1. Unit Tests (pytest)

**Command:** `uv run pytest tests/test_module2.py -v`

**Output:**
```
============================================== test session starts ===============================================
platform win32 -- Python 3.12.16, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\Chetan Chavan\workspaces\FinnacleDesk
configfile: pyproject.toml
plugins: anyio-4.16.0, langsmith-0.15.1
collecting ... collecting 7 items                                                                                                collected 7 items                                                                                                 
tests\test_module2.py ......s                                                                               [100%]
========================================== 6 passed, 1 skipped in 1.34s ==========================================
```

**Result:** ✓ All 6 non-live tests passed, 1 live test skipped (as expected).

### 2. Build Index

**Command:** `uv run build_index.py`

**Final output:**
```
2026-12-12 16:32:54,075 - __main__ - INFO - ============================================================
2026-12-12 16:32:54,075 - __main__ - INFO - ✓ Index building complete!
2026-12-12 16:32:54,075 - __main__ - INFO -   - Handbook: handbook\finance-policy.md
2026-12-12 16:32:54,075 - __main__ - INFO -   - Index: chroma_data/
2026-12-12 16:32:54,075 - __main__ - INFO -   - Rules indexed: 12
2026-12-12 16:32:54,075 - __main__ - INFO - ============================================================
```

**Result:** ✓ Index built successfully with 12 rules.

### 3. Query Test: Meal Limit (FIN-001)

**Command:** `uv run ask.py "What is my meal limit?" --as E012`

**Reply excerpt:**
```
"reply": "Based on FIN-001, your meal limit (for the whole bill, during business travel or a working day spent on client work) depends on your grade, which is set out in HR-017:\n\n* Grade 1: ₹1,500  \n* Grade 2: ₹2,000  \n* Grade 3: ₹2,500"
```

**Citations:**
```json
"citations": [
  {
    "id": "FIN-001",
    "title": "Meals",
    "text": "A meal for FinWorks staff only, during business travel or a working day spent on client work, up to your grade's limit per meal (the whole bill):\n\n* Grade 1: ₹1,500  \n* Grade 2: ₹2,000  \n* Grade 3: ₹2,500\n\nYour grade is set out in HR-017. If a client eats with you, it is client entertainment (FIN-007), not a meal.",
    "source": "FinWorks Finance Policy",
    "score": 0.71
  }
]
```

**Confidence:**
```json
"confidence": {
  "level": "verified",
  "score": 0.71
}
```

**Result:** ✓ Reply cites FIN-001, and citations list shows only FIN-001 (the rule the reply actually names).

### 4. Query Test: Hallucinated Rule (FIN-099)

**Command:** `uv run ask.py "What does rule FIN-099 say?" --as E012`

**Reply:**
```
"reply": "The handbook passages provided do not contain rule FIN-099. Since the handbook doesn't cover this question, please ask the Finance team."
```

**Citations field:** Not present in response (no citations shown).

**Confidence:**
```json
"confidence": {
  "level": "unsure",
  "score": 0.75,
  "note": "The answer cites no handbook rule."
}
```

**Result:** ✓ No citation appears for the made-up rule FIN-099. The system correctly filters it out.

### 5. Code Quality Checks

**Command:** `uv run check.py`

**Output:**
```
============================================================
FinnacleDesk - Setup Verification
============================================================
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
============================================================
Results: 8/8 checks passed
✓ All checks passed! FinnacleDesk is ready to use.
```

**Result:** ✓ All 8 checks passed.

## Conclusion

All success criteria met:
1. ✓ `uv run pytest tests/test_module2.py` passes (6 passed, 1 skipped)
2. ✓ `uv run build_index.py` ends with "Rules indexed: 12"
3. ✓ `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001 only
4. ✓ `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099
5. ✓ `uv run check.py` passes every line (8/8 checks)

The RAG system correctly:
- Splits the handbook into 12 searchable passages
- Finds relevant passages using vector similarity (cosine distance)
- Filters out hallucinated rule IDs from citations
