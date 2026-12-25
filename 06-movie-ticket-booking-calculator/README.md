# 06 — Build a Movie Ticket Booking Calculator

**Type:** Workshop (guided)
**Status:** In progress, 3 of 21 steps
**Started:** Dec 19, 2026

## Starting point

Before step 1, Dec 19, 2026, 3:40 PM ET. All 21 steps are unmarked, and the Booleans and Conditionals theory section before it is complete:

![Workshop not started, system clock visible](screenshots/step-00-not-started.png)

## Step log

| Step | What I did | Screenshot |
|---|---|---|
| 1 | Created `base_price` and `age`, and printed both to check them | [pass](screenshots/step-01-pass.png) |
| 2 | Stored `seat_type` and `show_time` as strings, and printed both to check them | [pass](screenshots/step-02-pass.png) |
| 3 | Used `if age > 17:` to print the eligibility message conditionally. Fixed indentation; tests passed. | — |

## What tripped me up

- **Step 3 (first `if` statement):** Resolved; the code now passes. Earlier attempts: the condition `if age > 17:` was right, but Python stopped with `IndentationError: expected an indented block after 'if' statement on line 6`. [Screenshot](screenshots/step-03-stuck.png)
  - **Second attempt (3:20 PM):** same code, same error. freeCodeCamp's hint suggested adding `pass`, which would have hidden the problem instead of fixing it. [Screenshot](screenshots/step-03-stuck-2.png)
  - **Third attempt (6:37 PM, on my phone):** I rewrote it as `if age = 17:` with `print(age > 17)` under it, still not indented. That swapped the jobs of the two lines: the comparison moved into the `print`, the `if` got `=` (which stores a value) instead of `>` (which compares), and the message disappeared. [Code](screenshots/step-03-stuck-3-code.png), [tests](screenshots/step-03-stuck-3-tests.png), [instructions](screenshots/step-03-stuck-3-instructions.png)
  - **Fourth attempt (7:22 PM):** fixed line 6 back to `if age > 17:`. Line 7 was `print(age)`, still not indented, and printing the variable instead of the message. [Code](screenshots/step-03-stuck-4-code.png), [hint](screenshots/step-03-stuck-4-hint.png)
  - **Status:** passed.
