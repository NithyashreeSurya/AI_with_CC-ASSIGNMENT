'''
Assignment Number (12th Feb 2026)
Assignment Name : Smart Input Program
Description : Take user input and categorize age.
'''

name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")
if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior"
print("Hello", name)
print("Age group:", category)
print("Your hobby:", hobby)
print("Keep enjoying", hobby)