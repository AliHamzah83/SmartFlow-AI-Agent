from app.agent import process_request
from app.tools import send_email

text = "الإنترنت متوقف في الشركة ونحتاج حلًا عاجلًا"

result = process_request(text)

print("\nAgent Result:")
print(result)

if result["email_draft"]:

    approval = input("\nApprove sending email? (yes/no): ")

    approved = approval.strip().lower() == "yes"

    status = send_email(result["email_draft"], approved)

    print(status)
else:
    print("No email draft was created.")