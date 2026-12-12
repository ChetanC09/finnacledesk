# Requirements Verification Questions - Module 1

## Question 1: Retry behavior on transient errors
When Gemini returns a temporary error (like "503 The model is overloaded"), should we:

A. Retry only on specific error codes/messages  
B. Retry on any exception from Gemini  
C. Retry only on RuntimeError and its subclasses  
D. Other (please describe)

**Recommended:** B - Retry on any exception from Gemini, since the tests use `RuntimeError` to simulate failures and production might see various transient errors (network issues, rate limits, overload).

[Answer]: B. Retry on any exception from Gemini  

---

## Question 2: Error message format
When all 3 retry attempts fail, what should the GeminiAPIError message contain?

A. Just "Gemini API failed"  
B. "Gemini API failed after 3 attempts"  
C. The original error message from the last attempt  
D. Other (please describe)

**Recommended:** B - Clear, concise, and indicates the retry behavior without exposing potentially sensitive error details from the API.

[Answer]: B. "Gemini API failed after 3 attempts"  

---

## Question 3: Response text handling
If Gemini's response has no text (empty or missing), should we:

A. Return an empty string ""  
B. Raise GeminiAPIError  
C. Return a default message like "No response"  
D. Other (please describe)

**Recommended:** A - Return empty string "". The docstring says `reply: the answer's text ("" if there is none)`, and the handler can decide how to present it to the user.

[Answer]: A. Return an empty string ""  

---

## Question 4: Duration measurement
The function must return a "duration" field. Should this include:

A. Only the time for the successful call  
B. The total time including all retry attempts  
C. The time for the last attempt only  
D. Other (please describe)

**Recommended:** B - Total time including all retries, since that's the real cost to the user waiting for an answer. The docstring says "the seconds the call took, including any retries."

[Answer]: B. The total time including all retry attempts 

---

## Question 5: Tenacity decorator placement
Where should the tenacity retry decorator be applied?

A. On the entire `call_gemini()` function  
B. On an internal helper function that makes the actual API call  
C. Manually in a try/except loop  
D. Other (please describe)

**Recommended:** B - On an internal helper function. This keeps timing logic clean (we can time the whole operation including retries in the outer function), and separates retry concerns from the main function's responsibilities.

[Answer]: B. On an internal helper function that makes the actual API call

---

## Assumptions

1. **Library versions:** The versions in `pyproject.toml` are correct as given. If during implementation I find a version issue, I'll check PyPI and inform you.

2. **Test compatibility:** The existing tests in `test_module1.py` define the contract completely. The FakeClient simulates Gemini's response structure accurately.

3. **Token count accuracy:** Gemini's response always includes `usage_metadata` with the three token count fields when successful. If missing, we should raise an error rather than return zeros.

4. **System instruction format:** The `system_instruction` parameter should be passed as-is to `GenerateContentConfig`, not wrapped or modified.

5. **API key validation:** We assume the API key in `.env` is valid when present. We don't validate its format, only that it exists via `os.getenv()`.

6. **Logging:** We can use the existing logger for informational messages (not for errors, since those become exceptions), but won't log the API key or response content.
