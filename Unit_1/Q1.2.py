# Name: B Yakshita
# ERP Number: RU-25-10371
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = lower = digits = special = spaces = 0
for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = []
reversed_words = []
for word in words:
    clean = ''.join(ch.lower() for ch in word if ch.isalnum())
    if len(clean) > 1 and clean == clean[::-1]:
        palindrome_words.append(word)
    reversed_words.append(word[::-1])

print("Palindrome words:", palindrome_words if palindrome_words else "None")
print("Reversed words:", reversed_words)

# Mask email-like and phone-like text in the preview.
masked = []
for word in words:
    if "@" in word and "." in word:
        parts = word.split("@", 1)
        name = parts[0]
        masked.append((name[:1] + "*" * max(0, len(name)-1)) + "@" + parts[1])
    elif word.isdigit() and len(word) >= 7:
        masked.append("*" * (len(word)-4) + word[-4:])
    else:
        masked.append(word)
print("Masked preview:", " ".join(masked))

# Password policy: five independent checks.
checks = [
    len(password) >= 10,
    any(ch.islower() for ch in password) and any(ch.isupper() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    not any(ch.isspace() for ch in password)
]
labels = ["At least 10 characters", "Mixed uppercase and lowercase",
          "Contains a digit", "Contains a symbol", "No spaces"]
print("\n--- PASSWORD POLICY REPORT ---")
for label, passed in zip(labels, checks):
    print(label + ":", "Passed" if passed else "Failed")
score = sum(checks)
print("Password strength:", score, "/ 5")
