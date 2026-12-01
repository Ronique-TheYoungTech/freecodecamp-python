# 03 — Build an Employee Profile Validator

**Type:** Workshop (guided)
**Status:** Complete (Dec 1, 2026), all 22 steps
**Started:** Nov 30, 2026 · **Finished:** Dec 1, 2026

## What it does

Works with an employee's email address to practice Python's built-in string methods.

## What I'm practicing

- Python string methods
- `.find()`: returns the index (position) of the first match in a string
- Slicing with a variable as the stop point: `email[:at_position]`
- The `in` keyword: `'@' in email` gives `True` or `False`
- `.title()`: capitalizes the first letter of each word
- `.lower()`: makes every letter lowercase
- `.upper()`: makes every letter uppercase
- `.replace(old, new)`: swaps every match of one substring for another
- `.split(separator)`: breaks a string into a list of pieces at each separator
- `.join(list)`: the opposite of `.split()`, gluing a list back into one string with a separator
- `.startswith(prefix)`: `True` if a string begins with the prefix, otherwise `False`
- `.endswith(suffix)`: `True` if a string ends with the suffix, otherwise `False`
- `.count(substring)`: how many times a substring appears
- `.strip()` and method chaining: `messy_name.strip().title()`, where each method works on the result of the one before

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
- **Step 4 (slicing up to a found position):** I wrote `at_position = 'username'`, which overwrote my position number with the word "username" instead of creating a new `username` variable. Then I put the answer inside the braces, `{alice.johnson}`. Python read that as code and stopped with `NameError: name 'alice' is not defined`.
  - **Why it was wrong:** the left side of `=` is the name of the new variable, so it should have been `username`, not `at_position`. And `{}` in an f-string holds a variable name, never the answer itself.
  - **Fix:** `username = email[:at_position]`, then `print(f'Username: {username}')`.
  - **What clicked:** `[number]` is indexing (one character); `[start:stop]` with a colon is slicing (a piece). A blank start means from the beginning.
  - **Rule I took from it:** New result, new variable name on the left. The slice can stop at a variable: `[:at_position]` means "everything before the @", wherever it is.
- **Step 5 (the `in` keyword):** I wrote `has_at = email.find('@')` instead of using `in`, then printed `{True}` typed by hand instead of `{has_at}`.
  - **Why it was wrong:** `.find()` returns a position (`13`), not `True`/`False`; the step was teaching `in`, which answers yes or no. And `{True}` always prints True whatever the email holds. That's my hardcoding habit again, the third time in this workshop.
  - **Fix:** `has_at = '@' in email`, then `print(f'Has @ symbol: {has_at}')`.
  - **Rule I took from it:** Use the tool the step introduces. Inside `{}` goes the variable I created, never the answer.
- **Step 8 (quotes inside a string):** I printed `messy_name` on its own, so the output was just the name, without the `Original name: ` label or the single quotes around it.
  - **Why it was wrong:** the step wanted a labeled line with visible quotes around the name, so the extra spaces show. That needs an f-string. And because the output contains single quotes, the f-string itself has to be wrapped in double quotes. Otherwise Python thinks the string ends at the first inner `'`.
  - **Second attempt:** `print(f'Original name: {sARaH dAVis}')`. I put the name's value inside the braces instead of the variable name, and left out the single quotes. Python read `sARaH dAVis` as code and stopped with `SyntaxError: f-string: invalid syntax`.
  - **Third attempt:** the print line was finally right, but I'd replaced the `messy_name = '  sARaH dAVis  '` line instead of adding below it. With the variable gone, Python stopped with `NameError: name 'messy_name' is not defined`.
  - **Fix:** keep `messy_name = '  sARaH dAVis  '`, then on the next line `print(f"Original name: '{messy_name}'")`
  - **Rule I took from it:** To show one kind of quote in the output, wrap the string in the other kind. And a variable has to be created before any line that uses it; a new step adds lines, it doesn't replace the old ones.
- **Step 10 (chaining `.strip().title()`):** I chained the methods correctly on my own, `clean_name = messy_name.strip().title()`, but printed `clean_name` bare instead of in the labeled format `Cleaned name: 'Sarah Davis'`.
  - **Why it was wrong:** same output format as step 8: a label plus single quotes around the value, so the f-string needs double quotes outside.
  - **Second attempt:** `print(f"Cleaned name: {'Sarah Davis'}")`. I put the answer, with its quotes, inside the braces instead of the variable `clean_name`, so the output was right only by coincidence and the quotes didn't show.
  - **Fix:** `print(f"Cleaned name: '{clean_name}'")`
  - **Rule I took from it:** Read the expected output line before writing the print. The format is part of the task.
- **Step 11 (cleaning an email with `.strip().lower()`):** the chain was right, but `messy_email` had one space on each side instead of two, and I printed both variables bare instead of in the `Original email: '...'` and `Cleaned email: '...'` format.
  - **Why it was wrong:** the step spelled out two leading and two trailing spaces, and the expected output showed the labeled format. That's the same two details as steps 7 and 10.
  - **Second attempt:** fixed both prints, but line 22 still had one space on each side, so the checker still rejected `messy_email`.
  - **Fix:** `messy_email = '  SARAH.DAVIS@COMPANY.COM  '`, then `print(f"Original email: '{messy_email}'")` and `print(f"Cleaned email: '{clean_email}'")`.
  - **Rule I took from it:** Count the spaces the instructions ask for, and copy the output format from the example, not from memory.
- **Step 12 (`.upper()`):** I hardcoded `name_badge = 'SARAH DAVIS'`, then wrote `clean_name = name_badge.upper()`, which reversed the direction and overwrote `clean_name`. I also added single quotes to the print that the expected output doesn't have.
  - **Why it was wrong:** the badge should be produced from `clean_name`, not typed in. The new variable goes on the left of `=`, and the method is called on the existing one on the right. This step's output format has no quotes.
  - **Fix:** `name_badge = clean_name.upper()`, then `print(f'Name badge: {name_badge}')`.
  - **Rule I took from it:** New variable on the left, existing variable plus method on the right. Check each step's output format fresh; it isn't always the same as the last one.
- **Step 13 (reusing `.find()` and slicing on `clean_email`):** at first I didn't understand the step at all. Once I saw it was steps 3 and 4 again with three names swapped (`email` to `clean_email`, `at_position` to `at_pos`, `username` to `email_user`), I wrote the slice and both prints correctly. But I left `.find` out: `at_pos = clean_email('@')`. Python stopped with `TypeError: 'str' object is not callable`.
  - **Why it was wrong:** `clean_email('@')` tries to call the string itself like a function. Strings can't be called; only methods on them can, with a dot.
  - **Fix:** `at_pos = clean_email.find('@')`
  - **Rule I took from it:** A method is always `variable.method(...)`. Parentheses straight after a variable name mean I forgot the dot and the method name.
- **Step 14 (`.replace()`):** my chain was right, `display_name = email_user.replace('.', ' ').title()`, but the line above it overwrote `email_user` with the hand-typed answer `'Sarah Davis'`, and I printed `display_name` bare instead of as `Display name: Sarah Davis`.
  - **Why it was wrong:** `email_user` already held `sarah.davis` from step 13. Retyping it as `'Sarah Davis'` meant `.replace()` had no dot to replace, so the output came from what I typed, not from the method.
  - **Fix:** delete the `email_user = 'Sarah Davis'` line, keep the chain, then `print(f'Display name: {display_name}')`.
  - **Rule I took from it:** Never reassign a variable to the answer I expect. Let the method produce it.
- **Step 15 (`.replace()` to remove characters):** `phone_clean = phone.replace('-', '')` was right, but I printed `clean`, the variable name from the example, not my own. Python stopped with `NameError: name 'clean' is not defined`.
  - **Why it was wrong:** the example's names (`clean`, `phone`) aren't my variables unless I create them. My variable is `phone_clean`.
  - **Second attempt:** both variables printed, but with the labels `Phone:` and `Cleaned phone:`, which were Claude's guess when the instructions were cut off in my screenshot. The step's actual labels are `Phone with dashes:` and `Phone without dashes:`.
  - **Fix:** `print(f'Phone with dashes: {phone}')` and `print(f'Phone without dashes: {phone_clean}')`.
  - **Rule I took from it:** Example code shows the shape, not my names. Use the names the instructions ask me to create.
- **Step 16 (`.split()`):** `full_address` and `address_parts = full_address.split(', ')` were right, but my print came out as `Address parts '[...]'`: no colon after the label, and extra single quotes wrapped around the list.
  - **Why it was wrong:** the target is `Address parts: ['123 Main Street', 'Springfield', 'IL']`. Python prints a list's own brackets and quotes for me, so I don't add any.
  - **Fix:** `print(f'Address parts: {address_parts}')`
  - **Rule I took from it:** A list prints with its own `[ ]` and quotes. Match the label character for character, colon included.
- **Step 18 (`.startswith()`):** I mixed up the variable name and the method name: `employee_code.starts_with_emp('EMP')`. Python stopped with `AttributeError: 'str' object has no attribute 'starts_with_emp'`, my fourth error type.
  - **Why it was wrong:** `starts_with_emp` is the variable I'm supposed to create; `.startswith()` is the built-in method. A string only has the methods Python gives it, so it has no `starts_with_emp`.
  - **Fix:** `starts_with_emp = employee_code.startswith('EMP')`
  - **Rule I took from it:** Variable names (mine) go on the left of `=`; method names (Python's) come after the dot. An `AttributeError` means I called a method that doesn't exist, usually a typo or the wrong name.
- **Step 19 (`.endswith()`):** my first check didn't pass while I was still correcting the `.endswith` line; it passed a minute later with `ends_with_com = clean_email.endswith('.com')`.
- **Step 20 (printing four results):** I printed `Code: {employee_code}` correctly, then wrote `print(f'Starts with EMP: '{True}'')`, with the answer typed in the braces and extra single quotes inside a single-quoted f-string. Python stopped with `SyntaxError: invalid syntax`.
  - **Why it was wrong:** the inner `'` marks ended the f-string early, so Python couldn't read the line. And `{True}` is the answer, not the variable `starts_with_emp`. The expected output has no quotes at all.
  - **Second attempt:** all four prints used the right variables, but the last label was missing its colon: `Ends with .com {ends_with_com}` instead of `Ends with .com: {ends_with_com}`.
  - **Third attempt:** added the colon, but also typed the word `True` into the label: `Ends with .com: True {ends_with_com}`. The output came out as `Ends with .com: True True`, one True typed by me and one from the variable.
  - **Fix:** four plain f-strings, one per variable: `Code: {employee_code}`, `Starts with EMP: {starts_with_emp}`, `Clean email: {clean_email}`, `Ends with .com: {ends_with_com}`.
  - **Rule I took from it:** Same as steps 5 and 10. Inside `{}` goes the variable name, and I only add quotes when the expected output shows them.
- **Step 21 (`.count()`):** I wrote `dot_count = 'clean_email'` and `dash_count = 'employee_code'`, putting the variable names in quotes, then called `.count()` on those. Both printed `0`.
  - **Why it was wrong:** in quotes, `'clean_email'` is just the 11 letters c-l-e-a-n-_-e-m-a-i-l, which contain no dots. The output of `0` proved it was counting the wrong thing. Same mistake as step 11 of the Profile Generator, where I put `employee_info` in quotes.
  - **Second attempt:** I moved the counting into the print, `print(clean_email.count('.'))`, which showed the right numbers (2 and 2). But `dot_count` and `dash_count` still held the quoted text, so the variables the step asked for never got the counts.
  - **Fix:** `dot_count = clean_email.count('.')` and `dash_count = employee_code.count('-')`.
  - **Rule I took from it:** A variable name in quotes stops being the variable and becomes plain text. When a result looks impossible (0 dots in an email), check what the code is actually working on.
- **Step 22 (final labeled prints):** I moved the two count lines together and printed `Dots in email: {dot_count}` correctly, but left the second print bare as `print(dash_count)`, so it showed `2` instead of `Dashes in code: 2`.
  - **Fix:** `print(f'Dashes in code: {dash_count}')`
  - **Rule I took from it:** Every line of expected output gets its own label. Finish all of them before checking.

## Proof

Step 2 stuck (Nov 30, 2026, 11:59 AM ET): [screenshots/step-02-stuck.png](screenshots/step-02-stuck.png)

Step 2 passing after the fix (Nov 30, 2026, 12:01 PM ET): [screenshots/step-02-pass.png](screenshots/step-02-pass.png)

Step 3 stuck (Nov 30, 2026, 2:48 PM ET): [screenshots/step-03-stuck.png](screenshots/step-03-stuck.png)

Step 3 second attempt, typo (Nov 30, 2026, 2:54 PM ET): [screenshots/step-03-stuck-2.png](screenshots/step-03-stuck-2.png)

Step 3 passing (Nov 30, 2026, 2:55 PM ET): [screenshots/step-03-pass.png](screenshots/step-03-pass.png)

Step 4 stuck (Nov 30, 2026, 4:16 PM ET): [screenshots/step-04-stuck.png](screenshots/step-04-stuck.png)

Step 4 passing (Nov 30, 2026, 4:30 PM ET): [screenshots/step-04-pass.png](screenshots/step-04-pass.png)

Step 5 stuck (Nov 30, 2026, 4:41 PM ET): [screenshots/step-05-stuck.png](screenshots/step-05-stuck.png)

Step 5 passing (Nov 30, 2026, 4:43 PM ET): [screenshots/step-05-pass.png](screenshots/step-05-pass.png)

Step 6 passing on the first try, applying `in` on my own (Nov 30, 2026, 4:55 PM ET): [screenshots/step-06-pass.png](screenshots/step-06-pass.png)

Step 7 passing on the first try, a messy string with leading and trailing spaces (Nov 30, 2026, 6:04 PM ET): [screenshots/step-07-pass.png](screenshots/step-07-pass.png)

Step 8 stuck (Nov 30, 2026, 6:05 PM ET): [screenshots/step-08-stuck.png](screenshots/step-08-stuck.png)

Step 8 second attempt (Nov 30, 2026, 6:07 PM ET): [screenshots/step-08-stuck-2.png](screenshots/step-08-stuck-2.png)

Step 8 third attempt (Nov 30, 2026, 6:10 PM ET): [screenshots/step-08-stuck-3.png](screenshots/step-08-stuck-3.png)

Step 8 passing (Nov 30, 2026, 6:12 PM ET): [screenshots/step-08-pass.png](screenshots/step-08-pass.png). When I retyped `messy_name` I used one space on each side instead of the two step 7 asked for; the checker accepted it, but I restored the two spaces before step 9.

Step 1 passing (Nov 30, 2026, 11:40 AM ET, system clock visible): [screenshots/step-01-pass.png](screenshots/step-01-pass.png)

Step 9 passing on the first try, with the two spaces restored (Nov 30, 2026, 6:21 PM ET): [screenshots/step-09-pass.png](screenshots/step-09-pass.png)

Step 10 stuck (Nov 30, 2026, 6:31 PM ET): [screenshots/step-10-stuck.png](screenshots/step-10-stuck.png)

Step 10 second attempt (Nov 30, 2026, 6:36 PM ET): [screenshots/step-10-stuck-2.png](screenshots/step-10-stuck-2.png)

Step 10 passing (Nov 30, 2026, 6:37 PM ET): [screenshots/step-10-pass.png](screenshots/step-10-pass.png)

Step 11 stuck (Nov 30, 2026, 6:43 PM ET): [screenshots/step-11-stuck.png](screenshots/step-11-stuck.png)

Step 11 second attempt (Nov 30, 2026, 6:47 PM ET): [screenshots/step-11-stuck-2.png](screenshots/step-11-stuck-2.png)

Step 11 passing, halfway through the workshop (Nov 30, 2026, 6:51 PM ET): [screenshots/step-11-pass.png](screenshots/step-11-pass.png)

Step 12 stuck (Nov 30, 2026, 6:55 PM ET): [screenshots/step-12-stuck.png](screenshots/step-12-stuck.png)

Step 12 passing (Nov 30, 2026, 6:58 PM ET): [screenshots/step-12-pass.png](screenshots/step-12-pass.png)

Step 13 stuck (Nov 30, 2026, 7:08 PM ET): [screenshots/step-13-stuck.png](screenshots/step-13-stuck.png)

Step 13 passing (Nov 30, 2026, 7:10 PM ET): [screenshots/step-13-pass.png](screenshots/step-13-pass.png)

Step 14 stuck (Nov 30, 2026, 7:15 PM ET): [screenshots/step-14-stuck.png](screenshots/step-14-stuck.png)

Step 14 passing (Nov 30, 2026, 7:16 PM ET): [screenshots/step-14-pass.png](screenshots/step-14-pass.png). I added the label, but the hardcoded `email_user = 'Sarah Davis'` line is still there. The checker accepted it because the output matches, but the output comes from my typing, not from `.replace()`. I deleted that line before step 15, so the display name now comes from `.replace()`.

Step 15 stuck (Nov 30, 2026, 7:18 PM ET): [screenshots/step-15-stuck.png](screenshots/step-15-stuck.png)

Step 15 second attempt (Nov 30, 2026, 7:21 PM ET): [screenshots/step-15-stuck-2.png](screenshots/step-15-stuck-2.png)

Step 15 passing (Nov 30, 2026, 7:23 PM ET): [screenshots/step-15-pass.png](screenshots/step-15-pass.png)

Step 16 stuck (Nov 30, 2026, 7:29 PM ET): [screenshots/step-16-stuck.png](screenshots/step-16-stuck.png)

Step 16 passing, my first list (Nov 30, 2026, 7:30 PM ET): [screenshots/step-16-pass.png](screenshots/step-16-pass.png)

Step 17 passing on the first try, `.join()` (Nov 30, 2026, 7:32 PM ET): [screenshots/step-17-pass.png](screenshots/step-17-pass.png)

Step 18 stuck (Nov 30, 2026, 7:35 PM ET): [screenshots/step-18-stuck.png](screenshots/step-18-stuck.png)

Step 18 passing (Dec 1, 2026, 4:20 PM ET): [screenshots/step-18-pass.png](screenshots/step-18-pass.png)

Step 19 first check (Dec 1, 2026, 4:22 PM ET): [screenshots/step-19-stuck.png](screenshots/step-19-stuck.png)

Step 19 passing (Dec 1, 2026, 4:23 PM ET): [screenshots/step-19-pass.png](screenshots/step-19-pass.png)

Step 20 stuck (Dec 1, 2026, 4:42 PM ET): [screenshots/step-20-stuck.png](screenshots/step-20-stuck.png)

Step 20 second attempt, missing colon (Dec 1, 2026, 4:47 PM ET): [screenshots/step-20-stuck-2.png](screenshots/step-20-stuck-2.png)

Step 20 third attempt, `True True` (Dec 1, 2026, 4:48 PM ET): [screenshots/step-20-stuck-3.png](screenshots/step-20-stuck-3.png)

Step 20 passing (Dec 1, 2026, 4:49 PM ET): [screenshots/step-20-pass.png](screenshots/step-20-pass.png)

Step 21 stuck (Dec 1, 2026, 4:58 PM ET): [screenshots/step-21-stuck.png](screenshots/step-21-stuck.png)

Step 21 second attempt (Dec 1, 2026, 5:03 PM ET): [screenshots/step-21-stuck-2.png](screenshots/step-21-stuck-2.png)

Step 21 passing (Dec 1, 2026, 5:06 PM ET): [screenshots/step-21-pass.png](screenshots/step-21-pass.png). The `dash_count` print line is cut off in the screenshot; the output shows `2`, so I recorded it as `print(dash_count)`, matching the `dot_count` line above it.

Step 22 stuck (Dec 1, 2026, 5:32 PM ET): [screenshots/step-22-stuck.png](screenshots/step-22-stuck.png)

Workshop complete, 100% (Dec 1, 2026, 5:33 PM ET): [screenshots/step-22-complete.png](screenshots/step-22-complete.png)
