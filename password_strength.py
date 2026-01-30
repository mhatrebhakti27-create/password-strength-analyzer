import re

password = input("Enter password: ")

score = 0

# Length check
if len(password) >= 8:
    score += 1
else:
    print("❌ Password must be at least 8 characters long")

# Uppercase check
if re.search(r"[A-Z]", password):
    score += 1
else:
    print("❌ Add at least one uppercase letter")

# Lowercase check
if re.search(r"[a-z]", password):
    score += 1
else:
    print("❌ Add at least one lowercase letter")

# Number check
if re.search(r"[0-9]", password):
    score += 1
else:
    print("❌ Add at least one number")

# Special character check
if re.search(r"[!@#$%^&*()_+]", password):
    score += 1
else:
    print("❌ Add at least one special character")

# Final result
print("\nPassword Strength:")

if score <= 2:
    print("🔴 Weak Password")
elif score <= 4:
    print("🟠 Medium Password")
else:
    print("🟢 Strong Password")
