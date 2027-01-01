from ollama import chat
from app.classifier import classify_request
from app.tools import prepare_email
from app.authorization import authorize_route
from app.scope_checker import check_scope
DEPARTMENTS = {
    "IT": "it@company.com",
    "Finance": "finance@company.com",
    "HR": "hr@company.com",
    "General": "support@company.com"
}
def process_requestV1(text: str):

    # Step 1: Analyze request
    result = classify_request (text)

    # Step 2: Select department
    category = result.get("category", "General")

    if category not in DEPARTMENTS:
        category = "General"

    email = DEPARTMENTS[category]
    email_draft = prepare_email(
    email, category,result.get("priority", "Medium"),
    text)
    # Step 3: Prepare action
    return {
        "category": category,
        "priority": result.get("priority", "Medium"),
        "department_email": email,
        "action": "prepare_email",
        "status": "Pending Approval",
        "email_draft": email_draft,
    }

# Version 2: Agent with LLM Tool Calling

def process_request(text: str):
   
    result = classify_request(text)
    category = result.get("category", "General")
    if category not in DEPARTMENTS:
        category = "General"

    priority = result.get("priority", "Medium")
    email = DEPARTMENTS[category]
# Authorization check (temporary test role)
    if not authorize_route("employee", category):
        return {
            "category": category,
            "priority": priority,
            "department_email": None,
            "action": "authorization_denied",
            "status": "Route requires authorization",
            "email_draft": None
        }

    def create_draft() -> dict:
        """Prepare an email draft for the classified request."""
        return prepare_email(email, category, priority, text)

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": (
                    "Prepare an email draft for this request. "
                    "Use the create_draft tool. "
                    f"Request: {text}"
                )
            }
        ],
        tools=[create_draft]
    )

    email_draft = None
    for call in response.message.tool_calls or []:
        if call.function.name == "create_draft":
            email_draft = create_draft()
    # Validate email draft before approval
    if not email_draft:
        return {
        "category": category,
        "priority": priority,
        "department_email": email,
        "action": "validation_failed",
        "status": "Email draft requires review",
        "email_draft": None
     }
    return {
        "category": category,
        "priority": priority,
        "department_email": email,
        "action": "prepare_email" if email_draft else "no_tool_selected",
        "status": "Pending Approval" if email_draft else "No Draft",
        "email_draft": email_draft
    }