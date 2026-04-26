is_paid = input("insert yes is you paid (y/n): " ).lower()
plan = str(input("insert your plan  (string,basic,premium): ")).lower()

if is_paid == "n":
    status = "Block access"
elif plan == "premium":
    status = "full access"
elif plan == "basic":
    status = "Limited access"
else:
    status = "blocked"

print(f"Is paid: {'Yes' if is_paid == 'y' else 'No'}")
print(f"Your subscription access is: {status.title()}")