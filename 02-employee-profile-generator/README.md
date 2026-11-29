# 02 — Build an Employee Profile Generator

**Type:** Workshop (guided)
**Status:** In progress, step 4 passed (22% complete)

## What it does

Builds an employee profile from separate pieces of data stored in variables, starting with combining a first and last name into a full name.

## What I'm practicing

- String concatenation with the `+` operator
- Building new values from existing variables
- Storing and printing string data in new variables

## Output so far

```
John
Doe
John Doe
123 Main Street
```

## What tripped me up

- **Step 2 (string concatenation):** I wrote `full_name = 'John ' + ' Doe '`, typing the values in by hand instead of using the variables.
  - **Why it was wrong:** `'John'` in quotes is fixed text. `first_name` is a variable that points to whatever data is stored in it, so if the data changes, anything built from the variable updates with it. Hardcoded text doesn't.
  - **Fix:** `full_name = first_name + last_name`
  - **Rule I took from it:** Use the variable, don't retype the value.

- **Step 3 (adding a space):** I put a space in the code itself, `first_name  + last_name`, expecting it to show up in the output.
  - **Why it was wrong:** Python ignores spaces between pieces of code. Only text inside quotes becomes part of a string, so the space has to be its own string, `' '`, joined in with `+`.
  - **Fix:** `full_name = first_name + ' ' + last_name`
  - **Rule I took from it:** If I want something in the output, it has to be in the data (inside quotes), not just in how I format the code.

Screenshots of the attempts where I got stuck (Nov 29, 2026): [step 2](screenshots/step-02-stuck.png), [step 3](screenshots/step-03-stuck.png)

Step 3 passing after the fix (Nov 29, 2026): [screenshots/step-03-pass.png](screenshots/step-03-pass.png)

Step 4 passing (Nov 29, 2026, 3:55 PM ET, system clock visible): [screenshots/step-04-pass.png](screenshots/step-04-pass.png)
