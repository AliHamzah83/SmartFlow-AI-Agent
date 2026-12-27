import re
def prepare_email_V1(to, category, priority, request):

    subject = f"{priority} Priority - {category} Request"

    body = f"""
    Dear {category} Team,

    A new request has been received.
    Request: {request}
    Priority: {priority}
    Please review and take appropriate action.

    Best regards,
    SmartFlow AI
    """
    return {
        "to": to,
        "subject": subject,
        "body": body
    }
def validate_email_body(body: str) -> bool:
    if not body or len(body.strip()) < 20:
        return False

    # Detect Chinese characters
    if re.search(r"[\u3400-\u9FFF]", body):
        return False

    # Detect unwanted placeholders
    if re.search(r"\[[^\]]+\]", body):
        return False

    return True
def send_email_simulated(email_draft: dict, approved: bool):

    if not approved:
        return "Email sending cancelled."

    if not email_draft:
        return "Error: No email draft available."

    # Simulation only
    return f"Email simulated successfully to {email_draft['to']}"

# Version 2: LLM-Based Email Generation
def prepare_email(to, category, priority, request):

    # prompt = f"""
    # You are a professional corporate email assistant.

    # Write a formal email based on the employee's request.

    # Rules:
    # - Write in Arabic if the request is Arabic.
    # - Write in English if the request is English.
    # - Address the {category} department.
    # - Explain the employee's problem clearly.
    # - Request appropriate action.
    # - Do not invent information.
    # - Return only the email body.

    # Employee request: {request}
    # """
    prompt = f"""
    You are a professional corporate email assistant.
    Write a formal email based strictly on the employee request.

    Rules:
    1. If the request is Arabic, write the entire email in Arabic.
    2. If the request is English, write the entire email in English.
    3. Address the {category} department.
    4. Clearly explain the actual problem.
    5. Request appropriate action.
    6. Never invent details or additional problems.
    7. Do not include a subject line.
    8. Return only the email body.
    - Do not include To, From, Subject, or Date headers.
    - Do not generate placeholders such as [Your Name].
    - Write the actual email directly.
    - Never explain what you are doing.
    - Never apologize or mention language instructions.
    - Start with a professional greeting.
    - End with a professional closing.
    - Output only the final email text.
    Employee request:
    {request}
    """
    response = chat(
        model="qwen2.5:3b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        options={"temperature": 0.3}
    )
    # body = response.message.content.strip()
    # # Remove an unwanted subject line if generated
    # lines = body.splitlines()

    # if lines and lines[0].strip().lower().startswith(
    #     ("subject:", "الموضوع:")
    # ):
    #     body = "\n".join(lines[1:]).strip()
    # subject = f"{priority} Priority - {category} Request"
    body = response.message.content.strip()
# Remove unwanted subject and date lines
    lines = body.splitlines()
    cleaned_lines = []
    for line in lines:
        text = line.strip().lower()

        if text.startswith((
            "subject:",
            "الموضوع:",
            "date:",
            "التاريخ:"
            "to:",
            "from:",
            "إلى:",
            "من:"
        )):
            continue
        cleaned_lines.append(line)
    body = "\n".join(cleaned_lines).strip()
    body = body.replace("[Your Name]", "").strip()
    print("GENERATED EMAIL BODY:", repr(body))
    subject = f"{priority} Priority - {category} Request"

    return {
        "to": to,
        "subject": subject,
        "body": body
    }

import os
import smtplib
import ssl
from ollama import chat
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

def send_email(email_draft: dict, approved: bool):
    if not approved:
        return "Sending cancelled."

    if not email_draft:
        return "No email draft available."

    sender = os.getenv("SMTP_USER")
    password = os.getenv("SMTP_PASSWORD")
    recipient = os.getenv("EMAIL_TEST_RECIPIENT")

    if not all([sender, password, recipient]):
        return "Email configuration is incomplete."

    # Test only: send exclusively to your test address
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = email_draft["subject"]
    msg.set_content(email_draft["body"])

    try:
        with smtplib.SMTP_SSL(
            "smtp.gmail.com", 465,
            context=ssl.create_default_context(),
            timeout=20
        ) as smtp:
            smtp.login(sender, password)
            smtp.send_message(msg)

        return f"Email sent successfully to {recipient}"

    except (smtplib.SMTPException, OSError) as error:
        return f"Email sending failed: {type(error).__name__}"