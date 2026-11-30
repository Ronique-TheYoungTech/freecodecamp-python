# 03 — Build an Employee Profile Validator

**Type:** Workshop (guided)
**Status:** In progress, step 2 passed (9% complete)
**Started:** Nov 30, 2026

## What it does

Works with an employee's email address to practice Python's built-in string methods.

## What I'm practicing

- Python string methods

## What tripped me up

- **Step 2 (f-string with a variable):** I wrote `print(f'Email: alice.johnson@company.com')`. The output looked right, but I typed the email in by hand instead of using the `email` variable, so the check failed.
  - **Why it was wrong:** same mistake as step 2 of the Employee Profile Generator. A hardcoded value only matches by coincidence; change `email` and the output wouldn't follow.
  - **Fix:** `print(f'Email: {email}')`
  - **Rule I took from it:** Correct-looking output isn't the test. The code has to get the value from the variable.

## Proof

Step 2 stuck (Nov 30, 2026, 11:59 AM ET): [screenshots/step-02-stuck.png](screenshots/step-02-stuck.png)

Step 2 passing after the fix (Nov 30, 2026, 12:01 PM ET): [screenshots/step-02-pass.png](screenshots/step-02-pass.png)

Step 1 passing (Nov 30, 2026, 11:40 AM ET, system clock visible): [screenshots/step-01-pass.png](screenshots/step-01-pass.png)
