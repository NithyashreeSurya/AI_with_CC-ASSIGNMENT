'''
Assignment Number (7th Feb 2026)
Assignment Name : Password Authentication Program
Description : Check password strength using conditions like length, uppercase, lowercase, number and special character.
'''

import re
def check_password(password):
    if len(password) < 8:
        return "Password too short"
    if not re.search("[A-Z]", password):
        return "Add uppercase letter"
    if not re.search("[a-z]", password):
        return "Add lowercase letter"
    if not re.search("[0-9]", password):
        return "Add number"
    if not re.search("[@#$%^&*!]", password):
        return "Add special character"
    return "Strong password"
password = input("Enter password: ")
print(check_password(password))