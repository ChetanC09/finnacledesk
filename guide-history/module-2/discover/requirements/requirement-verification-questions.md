# Requirements Verification Questions: Module 2

## 1. How should `split_into_rules()` handle rules that have no text between their heading and the next heading?

**A.** Skip those rules entirely (don't include them in the returned list)  
**B.** Include them with an empty string as the text  
**C.** Include them with the title repeated as the text  
**D.** Other (please describe)

**Recommended:** B — Include them with an empty string, because the handbook structure determines what's a rule, and the tests expect 12 rules.

[Answer]: B

---

## 2. When the handbook has content after the last rule (such as a footer or appendix), should `split_into_rules()` include it?

**A.** Yes, as a separate item with rule_id = "FOOTER" or similar  
**B.** No, only content that starts with a rule heading is returned  
**C.** Yes, append it to the last rule's text  
**D.** Other (please describe)

**Recommended:** B — Only rule-headed sections are included, because the pattern defines what a rule is.

[Answer]: B

---

## 3. If Chroma returns a negative cosine distance (which can happen due to floating-point precision), how should `search()` handle the score?

**A.** Clamp it to 0.0 (since the spec says score is kept between 0 and 1)  
**B.** Use the absolute value  
**C.** Treat it as 0.0 distance (score = 1.0)  
**D.** Other (please describe)

**Recommended:** A — Clamp to 0.0, as the requirement states "kept between 0 and 1" and negative scores are meaningless.

[Answer]: A

---

## 4. When `found_rule_ids()` looks for rule IDs in the reply, should it be case-sensitive?

**A.** Yes, only exact uppercase matches like FIN-001 count  
**B.** No, treat fin-001 and FIN-001 as the same  
**C.** Check both the reply and passage IDs case-insensitively  
**D.** Other (please describe)

**Recommended:** A — The pattern is uppercase with digits, and Gemini should cite them exactly as they appear in the passages.

[Answer]: A

---

## 5. If the reply mentions the same rule ID multiple times, should `found_rule_ids()` return it once or multiple times?

**A.** Once only, in the position where it first appears  
**B.** Multiple times, once for each mention  
**C.** Once, but in the position where it last appears  
**D.** Other (please describe)

**Recommended:** A — The requirement says "in the order the reply first names them", which means deduplicated by first appearance.

[Answer]: A

---

## 6. Should the three functions handle or log errors (such as regex failures, missing metadata fields), or let exceptions propagate?

**A.** Let exceptions propagate (the caller handles them)  
**B.** Log warnings and return empty results  
**C.** Log warnings and return partial results  
**D.** Other (please describe)

**Recommended:** A — The existing code doesn't show error handling in these helper functions, and the test framework expects exceptions for invalid cases.

[Answer]: A

---

## Assumptions

1. **The saved handbook in `handbook/finance-policy.md` has exactly 12 rules** matching `RULE_ID_PATTERN`, as the test expects.

2. **Rule headings follow the pattern `### **FIN-001 Title**` or `### FIN-001 Title`** after cleaning (the cleaner removes the double asterisks).

3. **Chroma's `query()` method returns a dict with keys `ids`, `distances`, `metadatas`, and `documents`**, each a list of lists (one list per query).

4. **The metadata stored for each passage includes `rule_id`, `title`, `text`, and `source`**, as shown in `build_index.py`.

5. **The RULE_ID pattern `r"\b[A-Z]+-\d{3}\b"` in `handbook_search.py` is used to extract IDs from the reply**, not the pattern in `build_index.py` which is specific to headings.

6. **TOP_K is 5**, so `search()` returns at most 5 passages.
