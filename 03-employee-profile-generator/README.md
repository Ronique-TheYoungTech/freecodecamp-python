# 02 — Build an Employee Profile Generator

**Type:** Workshop (guided)
**Status:** Complete (Nov 29, 2026), all 18 steps

## What it does

Builds an employee profile from separate pieces of data stored in variables, starting with combining a first and last name into a full name.

## What I'm practicing

- String concatenation with the `+` operator
- Building new values from existing variables
- Storing and printing string data in new variables
- Appending to a string with the augmented assignment operator `+=`
- Storing a number as an integer (`employee_age = 28`, no quotes) rather than as text
- Converting a number to text with `str()` so it can be joined to a string
- String slicing with `string[start:stop]` (start included, stop excluded)
- Negative indexing: `[-3:]` takes the last three characters
- f-strings: putting variables straight into text with `f'...{variable}...'`, a cleaner alternative to `+` and `str()`

## Final output

```
John Doe is 28 years old
Experience: 5 years
Employee: John Doe | Age: 28 | Position: Data Analyst | Salary: $75000
DEV
2026
JD
001
```

(Step 6 removed the earlier `print()` calls; step 11 added this one back.)

## Reading my first error (step 9)

Step 9 had me add `employee_age` to the end of `employee_info` on purpose, to trigger an error:

```
Traceback (most recent call last):
  File "main.py", line 7, in <module>
TypeError: can only concatenate str (not "int") to str
```

- **Where:** line 7, the `employee_info` line.
- **What kind:** `TypeError`, meaning a value was the wrong data type for the operation.
- **Why:** `+` can join a string to a string, but `employee_age` is the integer `28`, not text. Python won't guess, so it stops.

**Fix (step 10):** convert the number to text first with `str()`: `employee_info = full_name + ' is ' + str(employee_age)`. `employee_info` now holds `John Doe is 28`.

## What tripped me up

- **Step 2 (string concatenation):** I wrote `full_name = 'John ' + ' Doe '`, typing the values in by hand instead of using the variables.
  - **Why it was wrong:** `'John'` in quotes is fixed text. `first_name` is a variable that points to whatever data is stored in it, so if the data changes, anything built from the variable updates with it. Hardcoded text doesn't.
  - **Fix:** `full_name = first_name + last_name`
  - **Rule I took from it:** Use the variable, don't retype the value.

- **Step 3 (adding a space):** I put a space in the code itself, `first_name  + last_name`, expecting it to show up in the output.
  - **Why it was wrong:** Python ignores spaces between pieces of code. Only text inside quotes becomes part of a string, so the space has to be its own string, `' '`, joined in with `+`.
  - **Fix:** `full_name = first_name + ' ' + last_name`
  - **Rule I took from it:** If I want something in the output, it has to be in the data (inside quotes), not just in how I format the code.

- **Step 5 (augmented assignment `+=`):** I wrote `address += 'Apartment 4B'` and got `123 Main StreetApartment 4B`, with nothing separating the street and the apartment.
  - **Why it was wrong:** `+=` glues the new text onto the end exactly as written, the same as `+`. The step asked for `', Apartment 4B'`, and the comma and space are part of that string.
  - **Fix:** `address += ', Apartment 4B'`
  - **Rule I took from it:** Same lesson as step 3. Separators (spaces, commas) are data, so they go inside the quotes. Also: strings are immutable, so `+=` doesn't change the old string; it builds a new one and points `address` at it.

- **Step 8 (building a sentence):** I got as far as `employee_info = full_name` and didn't know how to add the word `is` with a space before and after it.
  - **Second attempt:** `employee_info = full_name + 'is'`. Right idea, but I left out both spaces, which would print `John Doeis`.
  - **What I was missing:** the word and both spaces are one string, `' is '`, joined on with `+`. The instructions said "preceded and followed by a space," and I skimmed past it.
  - **Fix:** `employee_info = full_name + ' is '`
  - **Rule I took from it:** Third time for this one. Words and spaces that should appear in the output go inside the quotes, as their own piece.

- **Step 11 (finishing the sentence):** I added `+ ' employee_info '` to the end instead of `+ ' years old'`, and I hadn't added the `print()` yet.
  - **Why it was wrong:** putting a variable's name inside quotes turns it into plain text. Python would print the words "employee_info", not the value. It's the reverse of my step 2 mistake: there I typed values where a variable belonged; here I put a variable name where text belonged.
  - **Second attempt:** I added `print(employee_info)` but left `' employee_info '` in place. The output proved the problem: `John Doe is 28 employee_info`. Python printed the quoted name as literal text.
  - **Fix:** `employee_info = full_name + ' is ' + str(employee_age) + ' years old'`, then `print(employee_info)` on its own line.
  - **Rule I took from it:** Quotes mean "this exact text." No quotes means "the value stored under this name."

- **Step 12 (printing the right variable):** I built `experience_info` correctly on my own, including `str()` and the spacing, but printed `experience_years` instead, so the terminal showed just `5`.
  - **Why it was wrong:** `print()` shows whatever variable you hand it. Two similar names, and I picked the raw number instead of the finished sentence.
  - **Fix:** `print(experience_info)`, which shows `Experience: 5 years`.
  - **Rule I took from it:** When names look alike, check which one holds the value I actually want to show.

- **Step 14 (expanding the f-string):** I wrote `f'Employee: {full_name}' + Employee: [name] | Age: [age]`, pasting the example format onto the end, outside the quotes. Python stopped with `SyntaxError: invalid syntax`.
  - **Why it was wrong:** two problems. The extra text sat outside any quotes, so Python tried to read it as code and couldn't. And `[name]` and `[age]` were placeholders in the instructions meaning "put the real value here," not text to copy.
  - **Fix:** keep everything inside one f-string and put the variables in curly braces: `employee_card = f'Employee: {full_name} | Age: {employee_age}'`
  - **Rule I took from it:** With an f-string, the whole sentence lives inside one set of quotes, and every value goes in `{}`. No `+` needed. A `SyntaxError` means Python couldn't even read the line, unlike a `TypeError`, where it read it but the types didn't fit.

- **Step 15 (final card):** I extended the f-string but copied `[position]` and `[salary]` literally, left off the closing quote, and hadn't created the `position` and `salary` variables or added the `print()`. Python stopped with `SyntaxError: unterminated string literal`.
  - **Second attempt:** I added `position = 'Data Analyst'` and `salary = 75000` correctly (two of the four changes), but the `employee_card` line still had the square brackets and no closing quote, so the same `SyntaxError` came back.
  - **Why it was wrong:** "unterminated string literal" means a string was opened with `'` and never closed, so Python couldn't tell where the text ended. The square brackets repeated my step 14 mistake: placeholders in the instructions mean "put the variable here," which in an f-string means `{}`.
  - **Fix:** create `position = 'Data Analyst'` and `salary = 75000`, then `employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'`, then `print(employee_card)`.
  - **Rule I took from it:** Count the changes a step asks for before I start (this one asked for four), and make sure every opening quote has a closing one.

- **Step 16 (slicing):** I sliced correctly, `department = employee_code[0:3]`, but printed `employee_code` instead of `department`, so the terminal showed the whole code `DEV-2026-JD-001` instead of `DEV`.
  - **Why it was wrong:** same as step 12. I printed the original variable, not the new one I'd just built from it.
  - **Fix:** `print(department)`
  - **Rule I took from it:** After creating a new variable, the print almost always wants that new one. Check the last line of the instructions for which name to print.

- **Step 18 (negative slicing):** I wrote `last_three = string[-3:]`, copying the example's word `string` instead of using my actual variable. Python stopped with `NameError: name 'string' is not defined`.
  - **Why it was wrong:** in the instructions, `string` was a stand-in for "whatever string you're slicing," just like `[name]` and `[position]` in steps 14 and 15. I have no variable called `string`, so Python didn't know what I meant.
  - **Fix:** `last_three = employee_code[-3:]`, which gives `001`.
  - **Rule I took from it:** Generic words in example syntax (`string`, `[name]`, `var`) are placeholders. Swap in my real variable. A `NameError` means I used a name Python has never seen. That's my third error type, after `TypeError` (wrong data type) and `SyntaxError` (can't read the line).

Screenshots of the attempts where I got stuck (Nov 29, 2026): [step 2](screenshots/step-02-stuck.png), [step 3](screenshots/step-03-stuck.png), [step 5](screenshots/step-05-stuck.png), [step 8](screenshots/step-08-stuck.png), [step 8, second try](screenshots/step-08-stuck-2.png), [step 11](screenshots/step-11-stuck.png), [step 11, second try](screenshots/step-11-stuck-2.png), [step 12](screenshots/step-12-stuck.png), [step 14](screenshots/step-14-stuck.png), [step 15](screenshots/step-15-stuck.png), [step 15, second try](screenshots/step-15-stuck-2.png), [step 16](screenshots/step-16-stuck.png), [step 18](screenshots/step-18-stuck.png)

Step 3 passing after the fix (Nov 29, 2026): [screenshots/step-03-pass.png](screenshots/step-03-pass.png)

Step 4 passing (Nov 29, 2026, 3:55 PM ET, system clock visible): [screenshots/step-04-pass.png](screenshots/step-04-pass.png)

Step 5 passing (Nov 29, 2026, 3:59 PM ET, system clock visible): [screenshots/step-05-pass.png](screenshots/step-05-pass.png)

Step 6 passing (Nov 29, 2026, 4:00 PM ET, system clock visible): [screenshots/step-06-pass.png](screenshots/step-06-pass.png)

Step 7 passing (Nov 29, 2026, 4:03 PM ET, system clock visible): [screenshots/step-07-pass.png](screenshots/step-07-pass.png)

Step 8 passing (Nov 29, 2026, 4:06 PM ET, system clock visible): [screenshots/step-08-pass.png](screenshots/step-08-pass.png)

Step 9 passing with the expected TypeError (Nov 29, 2026, 4:08 PM ET, system clock visible): [screenshots/step-09-pass.png](screenshots/step-09-pass.png)

Step 10 passing (Nov 29, 2026, 4:10 PM ET, system clock visible): [screenshots/step-10-pass.png](screenshots/step-10-pass.png)

Step 11 passing (Nov 29, 2026, 4:15 PM ET, system clock visible): [screenshots/step-11-pass.png](screenshots/step-11-pass.png)

Step 12 passing (Nov 29, 2026, 4:18 PM ET, system clock visible): [screenshots/step-12-pass.png](screenshots/step-12-pass.png)

Step 13 passing, my first f-string, on the first try (Nov 29, 2026, 4:29 PM ET, system clock visible): [screenshots/step-13-pass.png](screenshots/step-13-pass.png)

Step 14 passing (Nov 29, 2026, 4:36 PM ET, system clock visible): [screenshots/step-14-pass.png](screenshots/step-14-pass.png)

Step 15 passing (Nov 29, 2026, 4:41 PM ET, system clock visible): [screenshots/step-15-pass.png](screenshots/step-15-pass.png)

Step 16 passing (Nov 29, 2026, 4:46 PM ET, system clock visible): [screenshots/step-16-pass.png](screenshots/step-16-pass.png)

Step 17 passing on the first try, slicing from the middle of a string (Nov 29, 2026, 4:49 PM ET, system clock visible): [screenshots/step-17-pass.png](screenshots/step-17-pass.png)

Workshop complete, 100% (Nov 29, 2026, 4:56 PM ET, system clock visible): [screenshots/step-18-complete.png](screenshots/step-18-complete.png)
