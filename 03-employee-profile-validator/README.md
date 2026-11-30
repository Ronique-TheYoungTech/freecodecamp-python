# 03 — Build an Employee Profile Validator

**Type:** Workshop (guided)
**Status:** In progress, step 3 passed (14% complete)
**Started:** Nov 30, 2026

## What it does

Works with an employee's email address to practice Python's built-in string methods.

## What I'm practicing

- Python string methods
- `.find()`: returns the index (position) of the first match in a string

## What tripped me up

- **Step 2 (f-string with a variable):** I wrote `print(f'Email: alice.johnson@company.com')`. The output looked right, but I typed the email in by hand instead of using the `email` variable, so the check failed.
  - **Why it was wrong:** same mistake as step 2 of the Employee Profile Generator. A hardcoded value only matches by coincidence; change `email` and the output wouldn't follow.
  - **Fix:** `print(f'Email: {email}')`
  - **Rule I took from it:** Correct-looking output isn't the test. The code has to get the value from the variable.
- **Step 3 (`.find()`):** I assigned `at_position = email` (the whole email, not the position), hardcoded the answer as `print('Position of @:13')`, and called `email.find('@')` on a separate line where it wasn't stored anywhere.
  - **Why it was wrong:** the method's result has to be saved in the variable, and the printed number has to come from that variable. Typing `13` by hand is the step 2 mistake again.
  - **Fix:** `at_position = email.find('@')`, then print `at_position` inside an f-string in the format the step asks for.
  - **Second attempt:** the code structure was right, but I typed `Postion` instead of `Position`. The checker compares the output character by character, so one missing letter failed it.
  - **Rule I took from it:** Call the method, store its result in a variable, print the variable. Never type the answer in myself. And compare my output to the expected output letter by letter before checking.

## Proof

Step 2 stuck (Nov 30, 2026, 11:59 AM ET): [screenshots/step-02-stuck.png](screenshots/step-02-stuck.png)

Step 2 passing after the fix (Nov 30, 2026, 12:01 PM ET): [screenshots/step-02-pass.png](screenshots/step-02-pass.png)

Step 3 stuck (Nov 30, 2026, 2:48 PM ET): [screenshots/step-03-stuck.png](screenshots/step-03-stuck.png)

Step 3 second attempt, typo (Nov 30, 2026, 2:54 PM ET): [screenshots/step-03-stuck-2.png](screenshots/step-03-stuck-2.png)

Step 3 passing (Nov 30, 2026, 2:55 PM ET): [screenshots/step-03-pass.png](screenshots/step-03-pass.png)

Step 1 passing (Nov 30, 2026, 11:40 AM ET, system clock visible): [screenshots/step-01-pass.png](screenshots/step-01-pass.png)
