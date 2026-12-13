# Requirements Verification Questions: Module 3a

## Q1: How should the tool handle an employee ID that exists in `employees.csv` but has no claims?
A) Return an empty list `[]`  
B) Return an error message  
C) Return `null`  
D) Other (please describe)

**Recommended:** A - Return an empty list, because "no claims" is a valid state, not an error. The test `test_an_unknown_employee_gets_no_claims` expects this.

[Answer]: 

---

## Q2: Should the tool verify that the asker_id is a valid employee (exists in `employees.csv`), or just filter claims by whatever ID is provided?
A) Filter only by the ID provided; don't check if the employee exists  
B) Check `employees.csv` first and raise an error if the employee doesn't exist  
C) Other (please describe)

**Recommended:** A - Filter by the provided ID. If the employee doesn't exist, they'll get an empty list. This keeps the tool simple and matches the test expectation.

[Answer]: 

---

## Q3: What date format should the `expense_date` and `submitted_on` fields use in the returned JSON?
A) YYYY-MM-DD (for example "2026-12-07")  
B) ISO 8601 with time (for example "2026-12-07T00:00:00Z")  
C) MM/DD/YYYY  
D) Other (please describe)

**Recommended:** A - The task says "dates as YYYY-MM-DD", and the test `test_each_claim_has_the_described_fields` expects `"2026-12-07"`.

[Answer]: 

---

## Q4: Should the tool return all fields from the CSV, or only specific fields?
A) Return all eight fields: claim_id, employee_id, expense_date, vendor, category, amount, status, submitted_on  
B) Return only the essential fields  
C) Other (please describe)

**Recommended:** A - The test checks for all eight fields: "claim_id", "employee_id", "expense_date", "vendor", "category", "amount", "status", "submitted_on". Note: `decided_by` from the CSV is not checked, so we might exclude it.

[Answer]: 

---

## Q5: How should the amount field be represented in the JSON?
A) As a number: `4200`  
B) As a string with currency: `"₹4200"` or `"4200 rupees"`  
C) As a string number: `"4200"`  
D) Other (please describe)

**Recommended:** A - As a number, since it's numeric data and the description says "amounts in rupees" (the unit is in the description, not the data).

[Answer]: 

---

## Q6: If `decided_by` is empty in the CSV (like for pending claims), should we include it in the output?
A) Include all fields from CSV including decided_by  
B) Exclude decided_by since the test doesn't check for it  
C) Other (please describe)

**Recommended:** B - The test checks for eight specific fields and doesn't mention decided_by. Keep the output focused on what's needed.

[Answer]: 

---

## Assumptions
1. The CSV files exist and are readable from the server's working directory at `data/expense_claims.csv` and `data/employees.csv`.
2. The CSV data is well-formed (no missing required fields, valid dates).
3. The "newest first" sort is by `submitted_on` date, not `expense_date`.
4. If two claims have the same `submitted_on` date, any order between them is acceptable.
5. The tool will read the CSV file on each call (no caching), since the file might change between calls.
