# Requirements - Module 1: The Gemini Call

## Goal
Implement `call_gemini(message_text, system_instruction)` in `gemini_client.py` to send a question to Google's Gemini API, retrieve the answer with accurate token counts, and handle transient failures with automatic retries. This enables FinnacleDesk to answer employee questions reliably and track usage costs precisely.

## Functional Requirements

### FR1: Send question to Gemini API
The function must call Gemini using the official client library:
- Create client with `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- Call `client.models.generate_content()` with `MODEL_NAME`, the message text, and system instruction wrapped in `types.GenerateContentConfig(system_instruction=...)`
- **Test:** Test `test_it_sends_the_question_and_the_instruction` verifies the model name, message text, and system instruction are sent correctly.

### FR2: Return answer with accurate token counts
The function must return a dictionary with:
- `reply`: The text from Gemini's response, or empty string if no text
- `usage_metadata`: A dict with `input_tokens`, `output_tokens`, `total_tokens` read from the response's `usage_metadata` fields (`prompt_token_count`, `candidates_token_count`, `total_token_count`)
- `duration`: Time in seconds for the entire operation, including all retries
- **Test:** Test `test_it_returns_the_real_token_counts` checks token counts match the response exactly. Test `test_it_reports_how_long_the_call_took` verifies duration is a number ≥ 0.

### FR3: Retry transient failures
When Gemini raises any exception, automatically retry:
- Maximum 3 attempts total
- Wait exponentially between retries: 1s, 2s, 4s (using tenacity's `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`)
- **Test:** Test `test_a_failure_is_retried` checks that one failure leads to a second attempt. Test `test_it_gives_up_after_three_attempts` verifies exactly 3 attempts are made before giving up.

### FR4: Report exhausted retries
After 3 failed attempts, raise `GeminiAPIError` with the message "Gemini API failed after 3 attempts". The handler in `handler.py` catches this and shows a friendly message to the user.
- **Test:** Test `test_it_gives_up_after_three_attempts` verifies `GeminiAPIError` is raised after 3 failures.

## Guardrails

### G1: API key security
The API key must be read from the environment via `os.getenv("GEMINI_API_KEY")` only. It must never be printed to logs, written to files, or included in error messages.
- **Enforcement:** Code reads key once from environment. Logging statements avoid key content.
- **Verification:** Manual review of code during implementation. The Finish stage runs `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` on staged files to ensure no keys are committed.

### G2: Preserve tracing integration
The existing `@traceable` decorator above `call_gemini()` must remain unchanged. LangSmith reads token counts from the returned `usage_metadata` to calculate costs.
- **Enforcement:** Only the function body changes; the decorator line stays.
- **Verification:** Test `test_it_returns_the_real_token_counts` indirectly verifies the structure matches what LangSmith expects.

### G3: No changes to given files
Only `gemini_client.py` changes (specifically the body of `call_gemini()`). The locked test file, handler, server, and CLI remain as-is.
- **Enforcement:** Implementation discipline.
- **Verification:** Git diff before commit shows only `gemini_client.py` modified.

## Implementation Notes

**Token count mapping:** Gemini returns `prompt_token_count` → `input_tokens`, `candidates_token_count` → `output_tokens`, `total_token_count` → `total_tokens`.

**Retry strategy:** Use an internal helper function decorated with tenacity's `@retry` to separate retry logic from timing. The outer `call_gemini()` measures total duration and formats the return dictionary.

**Empty response handling:** If `response.text` is missing or empty, return `""` for `reply` rather than raising an error.

## Testing Strategy
- **Unit tests:** All tests in `tests/test_module1.py` must pass. These use a fake Gemini client and require no API key.
- **Integration test:** `uv run ask.py "What is FinnacleDesk?" --as E012` must print a reply with real (non-zero) token counts.
- **System check:** `uv run check.py` must pass all checks, including the Gemini API test.
