# Execution Plan: Module 2

## Files to Change

### 1. `build_index.py`
**Change:** Fill `split_into_rules(text)` function (lines ~54-63)

**What it does:** Parse the cleaned handbook text using the given `RULE_ID_PATTERN` regex to find all rule headings. For each match, extract the rule_id (group 1) and title (group 2). The text runs from the end of the current heading to the start of the next heading (or end of file for the last rule). Return a list of dicts with rule_id, title, text, and full_content.

**Why:** The index builder needs passages to embed. Each rule becomes one searchable passage.

### 2. `handbook_search.py`
**Change:** Fill `search(question)` function (lines ~52-61)

**What it does:** 
1. Call `embed_question(question)` to get the vector
2. Call `open_collection()` to get the Chroma collection
3. Call `collection.query(query_embeddings=[vector], n_results=TOP_K)`
4. Extract results from Chroma's response (ids, distances, metadatas are lists of lists)
5. Build a list of dicts with rule_id, title, text, source from metadata, and score = max(0, 1 - distance)
6. Return the list (Chroma returns them best-first already)

**Why:** The handler needs to find relevant passages before calling Gemini.

**Change:** Fill `found_rule_ids(reply, passages)` function (lines ~64-71)

**What it does:**
1. Use `RULE_ID.findall(reply)` to extract all rule IDs from the reply
2. Build a set of rule IDs from passages for fast lookup
3. Keep only IDs that appear in both, preserving first-mention order and removing duplicates
4. Return the filtered list

**Why:** The handler uses this to show only citations the search actually found, preventing hallucinated rule IDs.

## Tests to Write

No new test files needed. The locked `tests/test_module2.py` already has:
- Tests for splitting (12 rules, FIN-001 structure)
- Tests for search (closest first, scores 0-1)
- Tests for filtering (made-up FIN-099 excluded)

## What Will NOT Be Done

- Not changing the handbook download or cleaning logic in `build_index.py`
- Not changing the embedding or Chroma storage in `build_index.py`
- Not changing `open_collection()` or `embed_question()` in `handbook_search.py`
- Not changing `handler.py` (it already calls these functions)
- Not changing the locked test file `tests/test_module2.py`
- Not adding logging to these functions (exceptions propagate to caller)
- Not adding user stories (this module has only technical deliverables)

## Order of Work

1. Fill `split_into_rules()` in `build_index.py` (can test immediately with pytest)
2. Fill `search()` in `handbook_search.py` (needs split_into_rules working)
3. Fill `found_rule_ids()` in `handbook_search.py` (independent, plain Python)
4. Run all tests and success criteria checks
