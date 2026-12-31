print("Welcome to ScamRadar")
message = input("paste the message here: ").lower()
score = 0
scam_words = ["won", "free", "prize", "click", "urgent", "otp", "bank", "link", "offer", "job", "pay"]
for word in scam_words:
    if word in message:
        score = score + 1
        print("Found:", word)
print("Risk Score:", score)
if score >= 3:
    print("Danger! This message is a scam")
elif score >= 1:
    print("Warning! This message looks suspicious")
else:
    print("This message looks safe")