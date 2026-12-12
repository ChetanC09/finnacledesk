# Requirements: Module 2 — RAG over the handbook

## Goal

The desk answers Finance questions using the company handbook instead of Gemini's general knowledge. The desk finds the closest handbook rules to the question using vector search (embeddings and cosine similarity), gives those passages to Gemini as context, and shows as sources only the rule IDs that the search actually found. This prevents hallucinated rule IDs (like FIN-099) from appearing as sources.

## Functional Requirements

### FR1: Split the handbook into searchable passages
`split_into_rules(text)` in `build_index.py` parses the cleaned handbook text and returns one passage per rule. Each passage is a dict with:
- `rule_id`: the rule identifier (e.g., "FIN-001")
- `title`: the rule title (e.g., "Meals")
- `text`: the rule's content from the end of its heading to the start of the next heading, whitespace trimmed
- `full_content`: formatted as `"{rule_id} {title}\n\n{text}"` for embedding

The function uses the given `RULE_ID_PATTERN` regex (`r'### \*\*([A-Z]+-\d{3}) (.+?)\*\*'`). Rules with no text between headings are included with empty text. Content without a rule heading is ignored.

**Test:** `uv run pytest tests/test_module2.py::test_the_handbook_splits_into_its_12_rules` and `test_each_rule_has_its_id_title_and_text` pass, showing 12 rules with FIN-001's text containing "2,500" but not "FIN-003".

### FR2: Search the handbook by meaning
`search(question)` in `handbook_search.py` finds the TOP_K (5) handbook passages closest to the question by cosine similarity. It:
1. Calls `embed_question(question)` to get the question's embedding vector
2. Calls `open_collection()` to get the Chroma collection
3. Queries Chroma with the vector, requesting TOP_K results
4. Returns a list of dicts (best match first), each with `rule_id`, `title`, `text`, `source` (from metadata), and `score` (1 minus the cosine distance, clamped to [0, 1])

**Test:** `uv run pytest tests/test_module2.py::test_the_closest_rule_comes_first` and `test_passages_are_best_first_with_all_their_fields` pass, showing FIN-003 first with score > 0.99 for a matching question, and all scores in descending order within [0, 1].

### FR3: Filter out hallucinated rule IDs
`found_rule_ids(reply, passages)` in `handbook_search.py` returns only the rule IDs that both:
1. The reply mentions (matched by the RULE_ID pattern `r"\b[A-Z]+-\d{3}\b"`)
2. The search actually found (present in `passages`)

The list is in the order the reply first names them, with no duplicates. This is plain Python with no AI call.

**Test:** `uv run pytest tests/test_module2.py::test_only_rule_ids_the_search_found_are_kept` and `test_a_made_up_rule_is_never_shown_as_a_source` pass, showing FIN-099 is never returned as a source when the search only found FIN-001 and FIN-003.

## Guardrails

**G1: No API keys in code or logs**  
The functions never read, print, or search `.env`. Keys stay in environment variables. The code check `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` finds nothing in staged files.

**G2: Only searched rules become sources**  
If Gemini invents a rule ID (like FIN-099) that wasn't in the search results, `found_rule_ids()` excludes it. This prevents the desk from citing rules the handbook doesn't have.

**G3: Preserve given functionality**  
The three functions don't change `build_index.py`'s download, cleaning, or embedding logic, nor `handbook_search.py`'s `open_collection()` or `embed_question()`, nor `handler.py`, nor the locked test file. The pinned `chromadb==1.5.9` stays unchanged.

## How Requirements Are Tested

| Requirement | Verification Method |
|-------------|---------------------|
| FR1: Split into 12 passages | `uv run pytest tests/test_module2.py` (split tests pass); `uv run build_index.py` ends with "Rules indexed: 12" |
| FR2: Search by meaning, best first | `uv run pytest tests/test_module2.py` (search tests pass); the live test (skipped by default) finds FIN-001 for "meal limit" |
| FR3: Filter hallucinated IDs | `uv run pytest tests/test_module2.py::test_a_made_up_rule_is_never_shown_as_a_source` passes; `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation |
| G1: Keys not exposed | Key check on staged files prints nothing |
| G2: Real IDs only | `uv run ask.py "What is my meal limit?" --as E012` cites only FIN-001 or other rules the reply names |
| G3: Given code unchanged | `uv run check.py` passes every line (import order, type hints, no unused code) |
