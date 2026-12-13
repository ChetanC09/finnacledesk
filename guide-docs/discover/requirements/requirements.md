# Requirements: Module 3a - Employee Expense Claims Tool

## Goal
Add a tool `get_my_expense_claims` to the MCP server that returns an employee's own expense claims as JSON, sorted newest first. This tool enforces data privacy: an employee sees only their claims, never another employee's data.

## Functional Requirements

### FR1: Return only the asker's claims
The tool returns the expense claims where `employee_id` matches the asker's ID from the request metadata. If the employee has no claims, return an empty list `[]`.

**Test:** Call the tool as E017; it returns only EXP-0033. Call it as E012; it returns only EXP-0027 and EXP-0031. Call it as E999 (unknown employee); it returns `[]`.

### FR2: Sort by newest first
Claims are sorted by `submitted_on` date in descending order (most recent submission first).

**Test:** E012's claims come back as EXP-0031 (submitted 2026-12-02) before EXP-0027 (submitted 2026-11-21).

### FR3: Return claims with eight fields
Each claim in the JSON list has: `claim_id`, `employee_id`, `expense_date`, `vendor`, `category`, `amount`, `status`, `submitted_on`. Dates use YYYY-MM-DD format. Amounts are numbers in rupees.

**Test:** E017's claim has all eight fields. The `expense_date` is `"2026-12-07"` (string). The `amount` is `4200` (number).

### FR4: Accept zero inputs
The tool has no input parameters. The AI model cannot specify an employee ID; it can only ask for "my claims."

**Test:** The tool's input schema has no properties. The MCP server rejects attempts to pass arguments.

### FR5: Identify the asker from request metadata
The tool reads `asker_id` from `ctx.request_context.meta`, which the desk sets. If there is no `asker_id`, the tool raises an error that mentions "asker."

**Test:** A call with no `_meta.asker_id` fails with an error message containing the word "asker."

## Guardrails

### G1: No cross-employee data access
The tool filters claims by the exact `asker_id` from request metadata. The AI model never controls this value, so it cannot retrieve another employee's claims regardless of how the question is phrased.

**How enforced:** The `asker_id` comes from `ctx.request_context.meta`, which the desk (not the model) sets. The tool's input schema is empty, so the model has no parameter to supply an employee ID.

### G2: Fail safely when asker is unknown
If the request has no `asker_id` in its metadata, the tool raises an error immediately rather than returning all claims or someone else's claims.

**How enforced:** The tool checks `getattr(ctx.request_context.meta, "asker_id", None)`. If `None`, it raises an error before reading any data.

### G3: No logging to standard output
The MCP server uses standard output for its protocol. Any print or stdout write breaks the connection. All logging goes to standard error.

**How enforced:** Use `logger.info()` or `logger.error()`, which write to stderr. Never call `print()` or write to `sys.stdout`.

## Non-Requirements
- The tool does not validate that the asker is a real employee in `employees.csv`. An unknown employee ID gets an empty list.
- The tool does not cache CSV data; it reads `data/expense_claims.csv` on every call.
- The tool does not filter by status (pending, approved, etc.). It returns all the asker's claims.
