PASSWORD STRENGTH CHECKER

Overview

A simple Python command-line program that checks a password and gives it
a score out of 7. It checks the password’s length, character types, and
whether it appears in a local list of common passwords.

Files

main.py The Python program.

common.txt A text file containing common passwords, with one password
per line. The filename must be exactly “common.txt” because that is the
filename used in main.py. Keep this file in the same folder as main.py.

Requirements

-   Python 3
-   No external Python packages are required. The program uses the
    built-in string module.

How to Run

1.  Make sure main.py and common.txt are in the same directory.

2.  Open a terminal in that directory.

3.  Run:

        python main.py

4.  Enter a password when prompted.

Scoring System

The maximum score is 7 points.

1.  Common-password check If the entered password is found in
    common.txt, the program immediately displays a score of 0/7 and
    exits.

2.  Password length (up to 4 points)

    -   More than 8 characters: +1 point
    -   More than 12 characters: +1 additional point
    -   More than 17 characters: +1 additional point
    -   More than 20 characters: +1 additional point

3.  Character types (up to 3 points) The program checks for:

    -   Uppercase letters (A-Z)
    -   Lowercase letters (a-z)
    -   Digits (0-9)
    -   Punctuation characters

    It awards one point for each additional character type after the
    first:

    -   2 different types: +1 point
    -   3 different types: +2 points in total
    -   4 different types: +3 points in total

Result Labels

-   Score below 4: Quite weak
-   Score equal to 4: OK
-   Score of 5: Pretty good
-   Score of 6 or 7: Strong

Example

If a password has 14 characters and contains uppercase letters,
lowercase letters, and digits: - Length: 2 points (more than 8 and more
than 12 characters) - Character types: 2 points (3 different types) -
Total: 4/7 (OK), provided it is not found in common.txt.

Notes and Limitations

-   The common-password check only works with the passwords included in
    common.txt. It does not check online databases or data breaches.
-   This is a beginner-level educational checker, not a complete
    security assessment. A high score does not guarantee that a password
    is secure.
-   Do not enter or store your real personal passwords in test files or
    demonstrations.
-   The program uses exact matching for the common-password list, so
    matching is case-sensitive.

Author

Created as a Python practice project.
