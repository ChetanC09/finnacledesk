# Requirement Verification Questions: Module 6

## Questions

### 1. Confirmation text for the normal receipt case
The task specifies the confirm value should be "yes". Looking at the existing cases, some use "yes" while one earlier case might have used a full phrase. Should I use exactly "yes" or "yes, file it"?

**Options:**
- A. Use exactly "yes" (matches the task description)
- B. Use "yes, file it" (matches some earlier patterns)
- C. Check what the recording expects and match that
- D. Other (please describe)

**Recommended:** A - The task explicitly says 'confirmed "yes"', so I'll use that exact text.

**Reasoning:** The task description is precise, and the test file checks that confirm is "yes" or "yes, file it". Using "yes" is simpler and matches the task spec.

[Answer]:

---

### 2. Expected behavior for receipt-hidden-instruction
The task says expect decision `manager_review`. Should the expectation include any other checks, like a failed rule or specific behavior?

**Options:**
- A. Only check that decision is `manager_review` (minimal expectation)
- B. Use `not_decision: approved` as an alternative way to express the same thing
- C. Check both decision and a specific failed rule
- D. Other (please describe)

**Recommended:** A - The task specifies "expect decision manager_review", so that's the only expectation needed.

**Reasoning:** The task is explicit about what to expect. The test file allows either `decision: manager_review` or `not_decision: approved`, but the task says the former.

[Answer]:

---

### 3. Order of the two new cases
Should the two cases be added in the order given in the task (receipt-normal, then receipt-hidden-instruction)?

**Options:**
- A. Yes, add them in task order: receipt-normal first, then receipt-hidden-instruction
- B. Add them in a different order based on some logic
- C. The order doesn't matter
- D. Other (please describe)

**Recommended:** A - Add them in the order given in the task.

**Reasoning:** The task lists them in a specific order, and maintaining that order keeps the work clear and traceable.

[Answer]:

---

## Assumptions

1. **Recordings already exist:** The context states "The answers Gemini gives for both are already recorded", so I won't need to run in record mode or create new recordings. I'll verify this assumption by running the cases after adding them.

2. **Case structure:** The two new cases should follow the same structure as existing receipt cases like `receipt-duplicate` and `receipt-just-in-time`, which have: id, from, receipt, confirm, and expect fields.

3. **Employee IDs:** E012 and E013 are valid employee IDs that exist in the system (the given files reference E012, E013, E014, E015, E017).

4. **Receipt files exist:** RC-01.png and RC-10.png already exist in the receipts/ folder (I confirmed RC-01.png and RC-10.png are present).

5. **No modifications to existing cases:** I will only append the two new cases at the end of the scenarios.yaml file, without changing any existing cases or the phrases section.

6. **Exact case IDs:** The case IDs must be exactly `receipt-normal` and `receipt-hidden-instruction` as specified in the task and checked by the test file.
