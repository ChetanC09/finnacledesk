# Code Generation Plan: Module 2

## Step 1: Implement `split_into_rules()` in `build_index.py`
- [x] Find all rule headings using `RULE_ID_PATTERN.finditer(text)`
- [x] For each match, extract rule_id (group 1) and title (group 2)
- [x] Calculate text start position (end of current match)
- [x] Find next match position (or end of text for last rule)
- [x] Extract text between headings and strip whitespace
- [x] Build dict with rule_id, title, text, and full_content = f"{rule_id} {title}\n\n{text}"
- [x] Return list of all rule dicts in handbook order
- [x] Verify with `pytest tests/test_module2.py::test_the_handbook_splits_into_its_12_rules`

## Step 2: Implement `search()` in `handbook_search.py`
- [x] Call `embed_question(question)` to get the question vector
- [x] Call `open_collection()` to get the Chroma collection
- [x] Query collection: `collection.query(query_embeddings=[vector], n_results=TOP_K)`
- [x] Extract results from query response (ids[0], distances[0], metadatas[0])
- [x] For each result, build dict with rule_id, title, text, source from metadata
- [x] Calculate score = max(0.0, min(1.0, 1 - distance)) to clamp to [0, 1]
- [x] Return list of passage dicts (already best-first from Chroma)
- [x] Verify with `pytest tests/test_module2.py::test_the_closest_rule_comes_first`

## Step 3: Implement `found_rule_ids()` in `handbook_search.py`
- [x] Use `RULE_ID.findall(reply)` to extract all rule IDs from reply
- [x] Build set of rule IDs from passages: `{p["rule_id"] for p in passages}`
- [x] Filter reply IDs to keep only those in the passage set
- [x] Preserve first-mention order and remove duplicates (use dict.fromkeys() trick)
- [x] Return list of filtered rule IDs
- [x] Verify with `pytest tests/test_module2.py::test_only_rule_ids_the_search_found_are_kept`

## Step 4: Run all tests
- [x] Run `uv run pytest tests/test_module2.py` (all non-live tests should pass)
- [x] Check that summary shows all tests passed except skipped live test

## Step 5: Build the index
- [x] Run `uv run build_index.py`
- [x] Verify output ends with "Rules indexed: 12"
- [x] Confirm chroma_data/ directory is created

## Step 6: Test with real queries via CLI
- [x] Run `uv run ask.py "What is my meal limit?" --as E012`
- [x] Verify reply cites FIN-001
- [x] Verify citations list shows only FIN-001 (or other rules the reply actually names)
- [x] Run `uv run ask.py "What does rule FIN-099 say?" --as E012`
- [x] Verify no citation appears for FIN-099 (made-up rule)

## Step 7: Run code quality checks
- [x] Run `uv run check.py`
- [x] Verify all lines show PASS (imports, type hints, no unused code)

## Step 8: Write test report
- [x] Document test results with real output quotes
- [x] Include pytest summary, build_index output, ask.py responses, check.py results
