# 02 — Build an Employee Profile Generator

**Type:** Workshop (guided)
**Status:** In progress, at step 2

## What it does

Builds an employee profile from separate pieces of data stored in variables, starting with combining a first and last name into a full name.

## What I'm practicing

- String concatenation with the `+` operator
- Building new values from existing variables

## What tripped me up

- **Step 2 (string concatenation):** I wrote `full_name = 'John ' + ' Doe '`, typing the values in by hand instead of using the variables.
  - **Why it was wrong:** `'John'` in quotes is fixed text. `first_name` is a variable that points to whatever data is stored in it, so if the data changes, anything built from the variable updates with it. Hardcoded text doesn't.
  - **Fix:** `full_name = first_name + last_name`
  - **Rule I took from it:** Use the variable, don't retype the value.

Screenshot of the attempt where I got stuck (Nov 29, 2026): [screenshots/step-02-stuck.png](screenshots/step-02-stuck.png)
