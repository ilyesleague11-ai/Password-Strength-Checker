
import string
import getpass

# Load common passwords
with open('common.txt', 'r', encoding='utf-8', errors='replace') as f:
    common = f.read().splitlines()


def check(password):
    # TODO: Check whether the password is in the common list

    # TODO: Check uppercase and lowercase letters

    # TODO: Check special characters and digits

    # TODO: Calculate password length points

    # TODO: Calculate character type points

    # TODO: Determine password strength

    pass


# Get password securely
password = getpass.getpass("Enter your password: ")

check(password)
