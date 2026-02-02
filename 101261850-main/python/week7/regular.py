import re


email = input("what's your email? ")
if re.search(r"..+@..+\.edu", email):
    print("valid")
else:
    print("Invalid")
