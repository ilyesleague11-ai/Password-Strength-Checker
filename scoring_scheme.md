# Password Strength Scoring Scheme

## Maximum Score: 7 Points

### 1. Password Length (Maximum 4 Points)

- More than 8 characters: +1 point
- More than 12 characters: +1 point
- More than 17 characters: +1 point
- More than 20 characters: +1 point

### 2. Character Types (Maximum 3 Points)

The checker identifies four character types:

- Uppercase letters (A-Z)
- Lowercase letters (a-z)
- Digits (0-9)
- Special characters (!, @, #, etc.)

Points:
- 2 different types: +1 point
- 3 different types: +2 points
- 4 different types: +3 points

### 3. Strength Labels and Advice

| Score | Strength | Advice |
|---|---|---|
| 0–3 | Quite weak | Use a longer password and more character types. |
| 4 | OK | Increase the password length and improve its complexity. |
| 5 | Pretty good | Consider using a longer and more unique password. |
| 6–7 | Strong | Keep it unique and never reuse it across accounts. |

### 4. Common Password Check

If the password appears in the common-password list, its score is automatically 0/7, regardless of its length or character types.

### 5. Important Note

This scoring scheme is an educational example. A high score does not guarantee that a password is completely secure.
