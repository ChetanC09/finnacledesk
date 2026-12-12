# Code Generation Plan - Module 1: The Gemini Call

## Implementation Steps

### Step 1: Create the retry-decorated helper function
- [x] Inside `call_gemini()`, define internal function `_call_api_with_retry(client, message_text, system_instruction)`
- [x] Add `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))` decorator above it
- [x] In the helper body, create `config = types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] Call `response = client.models.generate_content(model=MODEL_NAME, contents=message_text, config=config)`
- [x] Return `response`

**Why:** Tenacity's `@retry` decorator automatically retries on any exception. By putting it on a helper function, we can time the entire operation (including retries) in the outer function.

### Step 2: Implement main function logic - setup
- [x] Record start time: `start_time = time.time()`
- [x] Get API key and create client: `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`

**Why:** We need the start time before any retries to measure total duration. The client is created once and passed to the helper.

### Step 3: Call helper with error handling
- [x] Wrap in try/except block
- [x] In try block, call `response = _call_api_with_retry(client, message_text, system_instruction)`
- [x] In except block, catch `Exception` and raise `GeminiAPIError("Gemini API failed after 3 attempts")`

**Why:** After 3 failed attempts, tenacity will let the last exception through. We catch it and convert to our custom error type that the handler expects.

### Step 4: Extract response data
- [x] Get text safely: `reply = getattr(response, "text", "")`
- [x] Get usage metadata: `usage = response.usage_metadata`
- [x] Extract token counts: `input_tokens = usage.prompt_token_count`, `output_tokens = usage.candidates_token_count`, `total_tokens = usage.total_token_count`

**Why:** `getattr(response, "text", "")` returns empty string if text attribute is missing, meeting FR3. Token counts come directly from Gemini's response for accuracy.

### Step 5: Calculate duration and return result
- [x] Calculate duration: `duration = time.time() - start_time`
- [x] Build return dictionary with keys: `reply`, `usage_metadata` (dict with `input_tokens`, `output_tokens`, `total_tokens`), `duration`
- [x] Return the dictionary

**Why:** Duration includes all retry time. The return format matches what tests expect and what LangSmith's `@traceable` decorator reads.

## Code Structure

```
def call_gemini(message_text, system_instruction):
    # Step 2: Setup
    start_time = ...
    client = ...
    
    # Step 1: Helper function with retry
    @retry(...)
    def _call_api_with_retry(client, message_text, system_instruction):
        config = ...
        response = ...
        return response
    
    # Step 3: Call with error handling
    try:
        response = _call_api_with_retry(...)
    except Exception:
        raise GeminiAPIError(...)
    
    # Step 4: Extract data
    reply = ...
    usage = ...
    input_tokens = ...
    output_tokens = ...
    total_tokens = ...
    
    # Step 5: Return
    duration = ...
    return {...}
```

## Verification During Implementation

After each step group (Steps 1-2, then 3-5):
- Code should have no syntax errors
- Imports at top should be unchanged
- `@traceable` decorator line should be untouched
- Function signature and docstring should be unchanged
