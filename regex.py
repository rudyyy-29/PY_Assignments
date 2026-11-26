import re


def validate_password(password: str) -> bool:
  pattern = (r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$")
  return bool(re.fullmatch(pattern, password))

password = input("Enter a password to validate: ")

if validate_password(password):
  print("Password is valid!")
else:
  print(
      "Invalid password. Must be 8+ characters with uppercase, lowercase, a"
      " number, and a special character (@$!%*?&)."
  )
