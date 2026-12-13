# Execution Plan: Module 3a

## Files to change

### 1. `finnacle_mcp_server/server.py`
**Changes:**
- Add an empty Pydantic input model `GetMyExpenseClaimsInput` with no fields
- Add the `get_my_expense_claims()` function decorated with `@mcp.tool()`
- Inside the function:
  - Read the asker ID from `ctx.request_context.meta` using `getattr()`
  - If no asker, raise an error
  - Read `data/expense_claims.csv` using Python's `csv` module
  - Filter claims where `employee_id` matches the asker
  - Sort by `submitted_on` descending (newest first)
  - Return JSON with eight fields per claim
  - Log the call to stderr using `logger.info()`

**Lines added:** Approximately 40-50 lines (import csv, model class, function with docstring, CSV reading logic, filtering, sorting, JSON building)

## Tests to run

### 1. `uv run pytest tests/test_module3a.py`
Runs all seven locked tests:
- Tool exists in MCP server
- E017 sees only EXP-0033
- E012 sees only their claims, newest first
- Claims have eight required fields with correct formats
- Tool has no input parameters
- Call without asker fails with appropriate error
- Unknown employee gets empty list

### 2. `uv run tools_check.py --as E017`
Manual check that E017 gets only their claim (EXP-0033).

### 3. `uv run tools_check.py --as E012`
Manual check that E012 gets only their claims in correct order.

### 4. `uv run check.py`
Project-wide validation (linting, type checking, etc.).

## What I will not do

- **Will not** modify `mcp_runtime.py` - it already handles the `_meta` passing correctly
- **Will not** modify `tests/test_module3a.py` - it's locked
- **Will not** modify the CSV data files - they are given
- **Will not** add caching or optimization - the tool reads CSV on each call as specified
- **Will not** add input validation for employee existence - unknown IDs return empty lists
- **Will not** add filtering by status or date range - the tool returns all the asker's claims
- **Will not** modify `handler.py` or the chat page - part 3b will integrate the tool with the agent
