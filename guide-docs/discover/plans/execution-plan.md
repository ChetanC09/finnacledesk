# Execution Plan - Module 1: The Gemini Call

## Files to Modify

### 1. `gemini_client.py`
**Change:** Fill the body of `call_gemini(message_text, system_instruction)`

**What stays:**
- All imports at the top
- `MODEL_NAME = "gemini-3.5-flash-lite"`
- `GeminiAPIError` class definition
- The `@traceable` decorator line above `call_gemini()`
- The function signature and docstring

**What changes:**
- Replace `raise NotImplementedError("Module 1: fill in call_gemini()")` with working implementation
- Add an internal helper function `_call_api_with_retry()` decorated with `@retry` from tenacity
- Implement timing logic to measure total duration
- Call the helper function and format the return dictionary

## Implementation Order

1. **Create the retry-decorated helper function** inside `call_gemini()` that:
   - Takes the client, message text, and system instruction
   - Makes the actual `generate_content()` call
   - Has `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))` decorator
   - Returns the raw response from Gemini

2. **Implement the main function body** that:
   - Records start time with `time.time()`
   - Creates the Gemini client with `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
   - Wraps the helper call in try/except to catch final failure after 3 attempts
   - Extracts text from response (using `getattr(response, "text", "")` to handle missing text safely)
   - Reads token counts from `response.usage_metadata`
   - Calculates duration
   - Returns formatted dictionary
   - On exhausted retries, raises `GeminiAPIError("Gemini API failed after 3 attempts")`

## Tests to Write

No new tests needed. The existing `tests/test_module1.py` is locked and complete. All tests will pass once implementation is correct.

## What We Will NOT Do

- Change any other files (`handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, or test files)
- Modify the `@traceable` decorator or its parameters
- Add logging of API keys or response content
- Change library versions in `pyproject.toml`
- Add input validation (the handler already validates; this function trusts its caller)
- Add custom error handling beyond the retry mechanism (let exceptions propagate naturally)

## Verification Steps

After implementation:
1. Run `uv run pytest tests/test_module1.py` - all tests must pass
2. Run `uv run ask.py "What is FinnacleDesk?" --as E012` - must show reply with real token counts
3. Run `uv run check.py` - all checks must pass
4. Git diff shows only `gemini_client.py` changed
