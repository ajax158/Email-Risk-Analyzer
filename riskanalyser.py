email = input("Enter the email content:\n").lower()

risk_score = 0

urgent_words = ["urgent", "immediately", "act now", "verify", "limited time"]
sensitive_words = ["password", "otp", "pin", "cvv", "bank account"]
threat_words = ["suspended", "blocked", "disabled", "closed"]

for word in urgent_words:
    if word in email:
        risk_score += 20

for word in sensitive_words:
    if word in email:
        risk_score += 30

for word in threat_words:
    if word in email:
        risk_score += 20

if "http://" in email or "https://" in email or "www." in email:
    risk_score += 30

if risk_score >= 60:
    level = "HIGH"
elif risk_score >= 30:
    level = "MEDIUM"
else:
    level = "LOW"

print("\n------ Analysis Result ------")
print("Risk Score:", risk_score)
print("Risk Level:", level)

if level == "HIGH":
    print("Warning: This email may be a phishing attempt.")
elif level == "MEDIUM":
    print("Be careful. Verify the sender before taking action.")
else:
    print("This email appears to be safe.")