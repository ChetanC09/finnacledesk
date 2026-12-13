# Code Generation Plan: Module 3a

## Steps

- [x] **Step 1:** Add `import csv` at the top of `finnacle_mcp_server/server.py` (after the existing imports)

- [x] **Step 2:** Create empty Pydantic input model `GetMyExpenseClaimsInput` with no fields, following the pattern of `SearchHandbookInput`

- [x] **Step 3:** Write the tool function `get_my_expense_claims()` with:
  - `@mcp.tool()` decorator
  - `ctx: Context` parameter (no other parameters, since input is empty)
  - Comprehensive docstring explaining what it returns, the eight fields, their formats (dates as YYYY-MM-DD, amounts in rupees), and that it takes no input

- [x] **Step 4:** Inside the function, read asker ID using `getattr(ctx.request_context.meta, "asker_id", None)`

- [x] **Step 5:** If asker ID is `None`, raise an error with message mentioning "asker"

- [x] **Step 6:** Log the call using `logger.info()` (to stderr), including the asker ID

- [x] **Step 7:** Open and read `data/expense_claims.csv` using `csv.DictReader`

- [x] **Step 8:** Filter the rows where `employee_id` equals the asker ID

- [x] **Step 9:** Sort the filtered claims by `submitted_on` in descending order (newest first)

- [x] **Step 10:** Build a list of dictionaries, each with eight fields: `claim_id`, `employee_id`, `expense_date`, `vendor`, `category`, `amount` (converted to int), `status`, `submitted_on`

- [x] **Step 11:** Return `json.dumps()` of the list with `ensure_ascii=False`, following the `search_handbook` pattern

- [x] **Step 12:** Run `uv run pytest tests/test_module3a.py` and verify all tests pass

- [x] **Step 13:** Run `uv run tools_check.py --as E017` and verify it shows only EXP-0033

- [x] **Step 14:** Run `uv run tools_check.py --as E012` and verify it shows EXP-0031 and EXP-0027 in that order

- [x] **Step 15:** Run `uv run check.py` and verify all checks pass
