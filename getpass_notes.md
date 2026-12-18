# Getpass Notes

## 1. What is `getpass`?

Python's built-in `getpass` module allows you to request a password without displaying the characters as the user types.

Unlike `input()`, which displays the entered text, `getpass()` hides the password.

```python
import getpass

password = getpass.getpass("Enter your password: ")
```

## 2. Where Does `getpass` Hide Typing?

- **Windows Terminal / PowerShell:** Usually hides password characters.
- **Linux / macOS Terminal:** Usually hides password characters.
- **Google Colab:** May display a secure password input field instead of showing the typed characters.
- **Some IDE consoles:** May not support hidden password input correctly. You might receive a warning, or the password may be displayed normally.

If `getpass()` does not work in your IDE, try running your program directly in a system terminal.

## 3. Keeping Passwords Private

To avoid exposing passwords:

- Never print the password using `print(password)`.
- Never save passwords in text files or source code.
- Never include passwords in error messages or debugging output.
- Avoid uploading real passwords to GitHub or other public repositories.
- Use test passwords when developing your application.

**Important:** Hiding typing with `getpass()` only prevents the password from appearing on the screen while typing. It does not encrypt the password or automatically protect it from being stored or exposed elsewhere.

## 4. Example

```python
import getpass

password = getpass.getpass("Enter your password: ")

print("Password received successfully!")
```

The password is accepted without being displayed in the terminal.
