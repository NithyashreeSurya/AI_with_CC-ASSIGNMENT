import re
def check_password(password):
    if len(password) < 8:
        return "Password too short"
    if not re.search("[A-Z]", password):
        return "Password must contain uppercase letter"
    if not re.search("[a-z]", password):
        return "Password must contain lowercase letter"
    if not re.search("[0-9]", password):
        return "Password must contain number"
    if not re.search("[@#$%^&*!]", password):
        return "Password must contain special character"
    return "Strong password"
password = input("Enter password: ")
result = check_password(password)
print(result)