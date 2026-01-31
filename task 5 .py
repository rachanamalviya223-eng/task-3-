import re
import sys
import time

# ---------- Animation Effects ----------
def type_effect(text, speed=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def scan_animation():
    type_effect("🔍 Running security scan", 0.05)
    for _ in range(4):
        sys.stdout.write("▮")
        sys.stdout.flush()
        time.sleep(0.4)
    print("\n")

# ---------- Password Logic ----------
def password_strength(password):
    conditions = {
        "Minimum 8 characters": len(password) >= 8,
        "At least 1 uppercase letter": bool(re.search(r"[A-Z]", password)),
        "At least 1 number": bool(re.search(r"\d", password)),
        "At least 1 special character": bool(re.search(r"[!@#$%^&*()_+=\-[\]{};':\"\\|,.<>/?]", password))
    }
    return conditions

# ---------- Program Start ----------
type_effect("🛡️ PASSWORD STRENGTH SCANNER")
type_effect("🔐 Your security starts with a strong password\n")

user_password = input("👉 Enter password: ")
scan_animation()

results = password_strength(user_password)
passed = 0

for rule, status in results.items():
    if status:
        type_effect(f"✅ {rule}")
        passed += 1
    else:
        type_effect(f"❌ {rule}")

print()

if passed == len(results):
    type_effect("🎉 STATUS: STRONG PASSWORD 💪")
else:
    type_effect("⚠️ STATUS: WEAK PASSWORD ❌")

type_effect("\n💡 Tip: Combine uppercase, numbers & symbols for maximum security!")
type_effect("🚀 Keep learning Python & cybersecurity!")
