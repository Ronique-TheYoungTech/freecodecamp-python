# 01 — Build a Python Photo Gallery

**Type:** Workshop (guided)
**Status:** Completed, 44 of 44 steps passed
**Started:** Dec 23, 2026
**Course:** freeCodeCamp, Python Programming Fundamentals

I started this one after finishing the Movie Ticket Booking Calculator. It is numbered 01 because it comes first in the curriculum, not because I did it first.

## What it does

Displays a photo gallery in the terminal using Python.

## Step log

| Step | What I did | Screenshot |
|---|---|---|
| 1 | Added the text `'Welcome to my Python Photo Gallery'` as a string on line 1. Nothing prints yet, because the string isn't inside a `print()` call. | [pass, Dec 23, 9:44 PM ET](screenshots/step-01-pass.png) |
| 2 | Printed the message with `print()`, so it now shows in the terminal. I added the `print()` on a new line and left the step 1 string on line 1, where it does nothing. | [pass, Dec 24, 7:59 PM ET](screenshots/step-02-pass.png) |
| 3 | Added the face `'(^_^)'` as a new string for the first picture. It isn't printed yet, so the terminal still shows only the welcome message. The leftover string from step 1 is gone. | [pass, Dec 24, 8:03 PM ET](screenshots/step-03-pass.png) |
| 4 | Stored the face in my first variable of this workshop, `person_face`. I typed it on a new line and left the step 3 string on line 3, where it does nothing. | [pass, Dec 24, 8:09 PM ET](screenshots/step-04-pass.png) |
| 5 | Printed the variable with `print(person_face)`, so the face now shows in the terminal. | [pass, Dec 24, 8:09 PM ET](screenshots/step-05-pass.png) |
| 6 | Created a second variable, `person_arms`, and printed it to check it. The line that prints the arms is hidden behind the pass message in my screenshot, so I left it out of `main.py`. | [pass, Dec 24, 8:24 PM ET](screenshots/step-06-pass.png) |
| 7 | Added a second `print()` call to display `person_arms`. The new line is hidden behind the pass message in this screenshot; `print(person_arms)` is visible in the step 8 one. | [pass, Dec 24, 8:26 PM ET](screenshots/step-07-pass.png) |
| 8 | Passed all 3 tests, working on my phone. Everything from line 9 down is hidden in the screenshot. `person_legs` and its `print()` first show up in the step 9 code. | [pass, Dec 24, 8:31 PM ET](screenshots/step-08-pass.png) |
| 9 | Printed two faces side by side by giving `print()` the same variable twice, separated by a comma: `print(person_face, person_face)`. | [pass, Dec 24, 8:35 PM ET](screenshots/step-09-pass.png) |
| 10 | Did the same for the arms and legs, so the first picture now shows two people. | [pass, Dec 24, 8:39 PM ET](screenshots/step-10-pass.png) |
| 11 | Turned the welcome message into a comment by putting `#` in front of it. Python skips that line, so the message no longer prints. | [pass, Dec 24, 8:41 PM ET](screenshots/step-11-pass.png) |
| 12 | Removed the `#`, so the welcome message prints again. | [pass, Dec 24, 8:42 PM ET](screenshots/step-12-pass.png) |
| 13 | Added a comment on line 1 that says what the program does. This screenshot cuts off the start of the comment; the [step 14 one](screenshots/step-14-stuck.png) shows it. | [pass, Dec 24, 8:43 PM ET](screenshots/step-13-pass.png) |
| 14 | Created the `frame` variable, on my second logged attempt (see below). The passing line is hidden in this screenshot; the variable shows up in the step 15 code. | [pass, Dec 24, 9:28 PM ET](screenshots/step-14-pass.png) |
| 15 | Put the frame on both sides of the faces: `print(frame, person_face, person_face, frame)`. Lines below 9 are hidden in this screenshot, so `main.py` keeps the arms and legs lines from step 14. | [pass, Dec 24, 9:38 PM ET](screenshots/step-15-pass.png) |
| 16 | Passed both tests. Line 9 is now `print(frame, person_arms, person_arms, frame)`, where the faces line was in step 15. Everything below it is hidden in this screenshot. The [step 19 code](screenshots/step-19-stuck.png) shows the faces, arms and legs lines in order, each with the frame. | [pass, Dec 24, 9:50 PM ET](screenshots/step-16-pass.png) |
| 17 | Joined the frame to a row of 13 equals signs with `+`: `print(frame + '=============')`. Everything below line 9 is hidden in this screenshot. Step 19 replaced this line with the full border. | [pass, Dec 24, 9:53 PM ET](screenshots/step-17-pass.png) |
| 18 | Line 9 is now an empty `print()`, which prints a blank line. Everything below it is hidden in this screenshot. The [step 19 code](screenshots/step-19-stuck-2.png) no longer has this line, so it isn't in `main.py`. | [pass, Dec 24, 10:05 PM ET](screenshots/step-18-pass.png) |
| 19 | Closed the frame with matching top and bottom borders, `print(frame + '=============' + frame)`, on my third logged attempt and with help (see below). | [pass, Dec 25, 8:44 AM ET](screenshots/step-19-pass.png) |
| 20 | Passed both tests. The new code is hidden in this screenshot; see step 21. | [pass, Dec 25, 8:48 AM ET](screenshots/step-20-pass.png) |
| 21 | My code now has a `cat_top` variable for the second picture and a line that prints it (added across steps 20 and 21). The quotes inside the string are written as `\'` so Python doesn't end the string early. | [pass, Dec 25, 8:50 AM ET](screenshots/step-21-pass.png), [full code](screenshots/step-21-code.png) |
| 22 | Created `cat_bottom` for the cat's legs. The `\\` in the string prints as a single backslash. It isn't printed yet. | [pass, Dec 25, 8:53 AM ET](screenshots/step-22-pass.png), [full code](screenshots/step-22-code.png) |
| 23 | Printed `cat_bottom`. It passed, but I put the line above the first picture, so the cat's legs print at the top and its head prints at the bottom. | [pass, Dec 25, 8:54 AM ET](screenshots/step-23-pass.png), [full code](screenshots/step-23-code.png) |
| 24 | Changed `cat_bottom` to four spaces, `//` and four backslashes, so the legs line up under the cat's body. Passed on my second logged attempt, with help (see below). The cat now prints in one piece. | [pass, Dec 25, 9:33 AM ET](screenshots/step-24-pass.png), [full code](screenshots/step-24-code.png) |
| 25 | Put the frame on both sides of the cat. Passed after two logged attempts (see below). | No pass screenshot; the [step 26 screen](screenshots/step-26-stuck.png) shows I had moved on by Dec 25, 4:46 PM ET |
| 26 | Closed the cat's frame with shorter top and bottom borders of 10 equals signs, on my third logged attempt and with help (see below). | [pass and full code, Dec 25, 5:02 PM ET](screenshots/step-26-pass.png) |
| 27 | Labeled each picture's `print()` calls with a comment, `# People photo` and `# Cat photo`. Passed on my laptop after the phone app kept rejecting it (see below). | [pass, Dec 25, 5:20 PM ET](screenshots/step-27-pass.png), [full code](screenshots/step-27-stuck-3.png) |
| 28 | Put `\n` at the start and end of the welcome message, so it prints with a blank line above and below it. Back on the phone app, and it passed there. Everything below line 17 is hidden in this screenshot, so `main.py` keeps those lines from step 27. | [pass, Dec 26, 5:23 PM ET](screenshots/step-28-pass.png) |
| 29 | Printed a line of 34 dashes above the welcome message with `print('-' * 34)`. Multiplying a string repeats it, and 34 is the length of the message. Everything below line 17 is hidden in this screenshot too. | [pass, Dec 26, 5:28 PM ET](screenshots/step-29-pass.png) |
| 30 | Printed a matching line of 34 dashes after the welcome message with `print('-' * 34 + '\n')`. | [pass, Dec 27](screenshots/744c23a68f7c7f56823d7980023651c9e5da4c6cd61d2bdc986949f731b8e3b9.jpg) |
| 31 | Completed step 31. | [pass, Dec 27](screenshots/b526dc18415689c5380aac56d1e4d1aef85595ebb4a70be724dc39650a086209.jpg) | 
| 32 | Completed step 32. | [pass, Dec 27](screenshots/5832fa1b75ba37de735164580223c7ef4066fd326a7eda41c3ae5e3c241e1b9c.jpg) | 
| 33 | Completed step 33. | [pass, Dec 27, 1:30 PM ET](screenshots/b868f931d52320022e4f99a0513701b470952d8391a87ad167b9c97a94aff2a4.jpg) [code](screenshots/9da8be8944df9a215bde48deb35a2d4d46721d3ccd67ce5f7973b0be008dc072.jpg) | 
| 34 | Completed step 34. | [code, Dec 27](screenshots/d5bb7afaf0e53c9118e1996560ea22224f9c98c0b55efa65295dca1b0ed09d64.jpg) [pass](screenshots/2dd287702b27a875913acae1a769f7d4e2ff34a2401127161a22a60284cce516.jpg) | 
| 35 | Completed step 35. | [pass, Dec 27](screenshots/20f4ddba347ab869010b9ed5b71f21b7a477bd8e34f8e9a5b4050686c2d670df.jpg) [code](screenshots/33155eec6b43c18351aae767b7eded09a0bc936b5beda46ddf5122d3703044c5.jpg) | 
| 36 | Completed step 36. | [pass, Dec 27](screenshots/2575b5ce84048af438ae4be7478fd4f13bbed49e8a1e5a6cee244a8e7dcd7d71.jpg) [code](screenshots/6a16c655012c61e2ef4a460a0e66587c3a519750a9b5743a3bd96c4c26ed97f9.jpg) | 
| 37 | Completed step 37. | [code, Dec 27](screenshots/2528fba614e866c8cdfdb77a14db3e3336498c0dcc13e76605ce2e287d664063.jpg) [pass](screenshots/bebcc38a06bc8be42c90301852526f49d6537d5f3fbef69818442307bd6ff19e.jpg) | 
| 38 | Completed step 38 after being stuck. | [instructions/tests, Dec 27](screenshots/f0b378990c29641c25ed5488771f0bd538fa6ddd6b58fc881b5f3393ea9522fe.jpg) [code/tests](screenshots/a0f8917d377308dc7506790b124da66aca6056742093301c3f98f77c1aa68128.jpg) | 
| 39 | Completed step 39 after being stuck. | [stuck, Dec 27](screenshots/a4d5f84201884717d9223b974262543f97d095421cd50240ab4c2db43a5587ce.jpg) [pass, Dec 27](screenshots/0be0cb2419f13417ae9042eea165d0238a21f8bba300e3869fd19e2fdff58c0d.jpg) | 
| 40 | Completed step 40. | [pass, Dec 27](screenshots/5a99e8aca6107603aeaf03ef385b1318e0c0ff932aeaddf0c75cfa4f5ceff906.jpg) | 
| 41 | Completed step 41. | [pass, Dec 27](screenshots/377a17ef976aafa078c1b09aa4837c314baf54ea9dc9d683139d65a399d73f00.jpg) | 
| 42 | Completed step 42. | [pass, Dec 27](screenshots/a8fe8e289bebf9893c215c9823d6ec41e248be6e139fd4b22f3766f81d624027.jpg) | 
| 43 | Completed step 43. | [pass, Dec 27](screenshots/dc3bd760578e7dcf035bcca49d809ca055a54d83f1e1e78aa427aba038cd6651.jpg) |
| 44 | Completed step 44. | [pass, Dec 27](screenshots/193959413fe15f91ff754bbafacb960825b5d89592ce225e9e58404fcb149b23.jpg) |

## What tripped me up

- **Step 14 (the `frame` variable):** the checker showed 0 of 2 tests passing with `frame = '||'` on line 8, which looks the same as the line the test asks for. [Screenshot, Dec 24, 9:07 PM ET](screenshots/step-14-stuck.png)
  - **What changed:** when it passed at 9:28 PM, line 8 was empty, so the variable was no longer there. Its new position is hidden in the screenshot. In the step 15 code the variable is back on line 8, above the prints, so I can't say the position was the problem. Cause still unknown.
- **Step 19 (top and bottom borders):** the test wants two `print(frame + '=============' + frame)` calls, one for each border. Mine showed 0 of 1 tests passing. Lines 9 and 10, above the faces, were empty, so the top border was missing. Anything below line 13 is hidden in the screenshot. [Screenshot, Dec 24, 10:08 PM ET](screenshots/step-19-stuck.png)
  - **Help:** I asked Claude how the code should look, and it showed me both border lines.
  - **Second attempt:** both borders are in the right place, but the top one on line 10 has 12 equals signs instead of 13, so only one line matches the test. [Screenshot, Dec 24, 10:18 PM ET](screenshots/step-19-stuck-2.png)
  - **Fix:** 13 equals signs in both borders. Passed Dec 25, 8:44 AM ET.
- **Step 24 (`cat_bottom`):** I wrote `' //\\\'`, with one space and three backslashes. The test wants four spaces and four backslashes. Backslashes work in pairs here, so my third one had no partner and escaped the closing quote instead, which means the string never ended. [Screenshot, Dec 25, 9:22 AM ET](screenshots/step-24-stuck.png)
  - **Help:** I asked Claude for the code, and it showed me the line.
  - **Fix:** `cat_bottom = '    //\\\\'`. Passed Dec 25, 9:33 AM ET.
- **Step 25 (framing the cat):** the checker showed 0 of 2 tests passing, although lines 21 and 22 look the same as the two lines it asks for. I had added them as new lines and left the old `print(cat_top)` and `print(cat_bottom)` above them, so the cat would print twice. [Screenshot, Dec 25, 9:42 AM ET](screenshots/step-25-stuck.png)
  - **Second attempt:** I removed the two old lines, so the cat prints once. The code runs and both lines still look the same as the ones the test asks for, but it shows 0 of 2 passing. [Screenshot, Dec 25, 9:48 AM ET](screenshots/step-25-stuck-2.png)
  - **Status:** passed later on Dec 25. I haven't recorded what fixed it.
- **Step 26 (the cat's borders):** the checker showed 0 of 1 tests passing. I had added a second border above and below the people, on lines 14 and 19, and none around the cat. The test message isn't open in the screenshot. [Screenshot, Dec 25, 4:46 PM ET](screenshots/step-26-stuck.png)
  - **Help:** Claude showed me where the borders go and how to count their width.
  - **Second attempt:** the borders are now around the cat, on lines 21 and 24, but they have 13 equals signs. The test asks for 10. [Screenshot, Dec 25, 5:01 PM ET](screenshots/step-26-stuck-2.png)
  - **Fix:** 10 equals signs in both of the cat's borders. Passed Dec 25, 5:02 PM ET.
- **Step 27 (labeling comments):** I wrote `# People photo` and `# Cat photo` correctly, but put them above the variables, on lines 4 and 11. The step asks for them above the `print()` calls that show each picture. The checker showed 0 of 2 tests passing. [Screenshot, Dec 25, 5:06 PM ET](screenshots/step-27-stuck.png)
  - **Second attempt:** both comments are now directly above the right `print()` calls and look the same as the ones the test asks for, but it shows 0 of 2 passing. Steps 14 and 25 did the same thing. [Screenshot, Dec 25, 5:08 PM ET](screenshots/step-27-stuck-2.png)
  - **Third attempt:** same comments in the same places after the code was cleaned up, still 0 of 2 in the phone app. [Screenshot, Dec 25, 5:15 PM ET](screenshots/step-27-stuck-3.png)
  - **What Claude found:** it typed the same code into step 27 on freeCodeCamp's website, without signing in, and the code passed. That points to the phone app, not my code.
  - **Fix:** I switched to freeCodeCamp's website on my laptop, and it passed Dec 25, 5:20 PM ET.

**Completion proof:** [progress screenshot, Dec 27](screenshots/progress/2d6a1a96206142b1f75df0786bc449b7f948e281bbcc524d70030625023be92d.jpg)
