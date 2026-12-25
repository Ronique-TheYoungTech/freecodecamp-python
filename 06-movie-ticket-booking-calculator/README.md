# 06 — Build a Movie Ticket Booking Calculator

**Type:** Workshop (guided)
**Status:** Complete, all 21 steps
**Started:** Dec 19, 2026 · **Finished:** Dec 23, 2026

## Starting point

Before step 1, Dec 19, 2026, 3:40 PM ET. All 21 steps are unmarked, and the Booleans and Conditionals theory section before it is complete:

![Workshop not started, system clock visible](screenshots/step-00-not-started.png)

## Step log

| Step | What I did | Screenshot |
|---|---|---|
| 1 | Created `base_price` and `age`, and printed both to check them | [pass](screenshots/step-01-pass.png) |
| 2 | Stored `seat_type` and `show_time` as strings, and printed both to check them | [pass](screenshots/step-02-pass.png) |
| 3 | Used `if age > 17:` to print the eligibility message conditionally. Fixed indentation; tests passed. | [pass](screenshots/step-03-pass.webp) |
| 4 | Added a second check, `if age >= 21:`, for Evening shows | [pass](screenshots/step-04-pass.png) |
| 5 | Added an `else` for users who are not eligible | [pass](screenshots/step-05-pass.webp) |
| 6 | Created the booleans `is_member` and `is_weekend` | [pass](screenshots/step-06-pass.webp) |
| 7 | Started `discount` at 0 | [pass](screenshots/step-07-pass.webp) |
| 8 | Used `if is_member:` (truthiness) to set the discount to 3 | [pass](screenshots/step-08-pass.webp) |
| 9 | Added the `else` message and printed the discount with `:.2f` | [pass](screenshots/step-09-pass.webp) |
| 10 | Combined two conditions with `and` | [pass](screenshots/step-10-pass.webp) |
| 11 | Changed `is_member` to `False` and saw the discount stay at 0 | [pass](screenshots/step-11-pass.webp) |
| 12 | Used `==` to add an extra charge for Evening shows | [pass](screenshots/step-12-pass.webp) |
| 13 | Added the `else` message and printed the extra charges | [pass](screenshots/step-13-pass.webp) |
| 14 | Used `or` to include weekends in the extra charge | [pass](screenshots/step-14-pass.webp) |
| 15 | Checked whether the booking conditions are met | [pass](screenshots/step-15-pass.webp) |
| 16 | Mixed `or` and `and` in one condition | [pass](screenshots/step-16-pass.webp) |
| 17 | Grouped conditions with parentheses | [pass](screenshots/step-17-pass.webp) |
| 18 | Nested an `if` to set the service charge for Premium seats | [pass](screenshots/step-18-pass.png) |
| 19 | Added an `else` to the nested `if` | [pass](screenshots/step-19-pass.png) |
| 20 | Added `elif` for Gold seats and printed the service charge | [pass](screenshots/step-20-pass.png) |
| 21 | Calculated `final_price` and printed it: `Final price of ticket: 20.00` | [pass](screenshots/step-21-pass.png) |

**About `main.py`:** it holds my code through step 20, copied from my screenshots. The step 21 lines are hidden behind the "Your code passes" message in my screenshot, so they aren't in the file yet.

All 21 steps marked complete, Dec 23, 2026, 9:16 PM ET: [progress screenshot](../progress/2026-12-23-progress.png)

## What tripped me up

- **Step 3 (first `if` statement):** Resolved; the code now passes. Earlier attempts: the condition `if age > 17:` was right, but Python stopped with `IndentationError: expected an indented block after 'if' statement on line 6`. [Screenshot](screenshots/step-03-stuck.png)
  - **Second attempt (3:20 PM):** same code, same error. freeCodeCamp's hint suggested adding `pass`, which would have hidden the problem instead of fixing it. [Screenshot](screenshots/step-03-stuck-2.png)
  - **Third attempt (6:37 PM, on my phone):** I rewrote it as `if age = 17:` with `print(age > 17)` under it, still not indented. That swapped the jobs of the two lines: the comparison moved into the `print`, the `if` got `=` (which stores a value) instead of `>` (which compares), and the message disappeared. [Code](screenshots/step-03-stuck-3-code.png), [tests](screenshots/step-03-stuck-3-tests.png), [instructions](screenshots/step-03-stuck-3-instructions.png)
  - **Fourth attempt (7:22 PM):** fixed line 6 back to `if age > 17:`. Line 7 was `print(age)`, still not indented, and printing the variable instead of the message. [Code](screenshots/step-03-stuck-4-code.png), [hint](screenshots/step-03-stuck-4-hint.png)
  - **Status:** passed.
- **Step 5 (`else`):** I put `else:` inside the `if`, indented, and above the `print` line, so the `if` had no body of its own. Python stopped with `SyntaxError: invalid syntax`. [Screenshot](screenshots/step-05-syntax-error.png)
  - **Fix:** keep the `if` body, then line `else:` up with `if` and indent its own `print` under it.
- **Step 8 (truthiness):** I wrote `if discount = 3`, which used `=` (assign) in a condition, left off the colon, and checked the wrong variable. Python stopped with `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` [Screenshot](screenshots/step-08-syntax-error.webp)
  - **Fix:** `if is_member:`, with `discount = 3` inside the body.
- **Step 9 (exact text):** I typed `does not qualifies` where the step asked for `does not qualify`, so the check failed. [Screenshot](screenshots/step-09-check-error.webp)
  - **Fix:** match the message in the instructions word for word.
