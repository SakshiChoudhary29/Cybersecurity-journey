
# Day 11 - Python String Methods

message = "  URGENT! Verify Your Bank Account Now  "

print("Original:", message)
print("Lowercase:", message.lower())
print("Uppercase:", message.upper())
print("Cleaned:", message.strip())
print("Replace:", message.replace("Bank", "Email"))
print("Words:", message.split())
print("Find urgent:", message.lower().find("urgent"))
print("Count a:", message.lower().count("a"))

# Mini practical: Clean a suspicious message
sms = "  CONGRATULATIONS! You Won A Prize  "

clean_sms = sms.strip().lower()

print("\nCleaned SMS:", clean_sms)
print("Contains congratulations:", "congratulations" in clean_sms)
