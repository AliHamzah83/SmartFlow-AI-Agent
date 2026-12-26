import json
from ollama import chat
MODEL = "qwen2.5:3b"
def classify_request(text: str):
    prompt = f"""
    Analyze the following request.
    Return ONLY valid JSON containing:
    category, priority, department, summary.
    Categories: IT, Finance, HR, General, Out_of_Scope
    Priorities: Low, Medium, High
    Rules:
      - Choose exactly ONE category.
      - Choose exactly ONE department.
      - Department must be a single value, not a list.
    Rules:
      - Internet or computer problems belong to IT.
      - If work is disrupted, priority is High.
      - Write the summary in Arabic.
      - If category is IT, department must be IT.
      - If category is Finance, department must be Finance.
      - If category is HR, department must be HR.
      - Summary must be written in Arabic only, never Chinese or other languages.
      - Classify requests based on their meaning, not keywords alone.
      - Out_of_Scope: Any message unrelated to company work.
      - General: Company-related requests that do not fit IT, Finance, or HR.
      - Do not classify casual conversations or personal messages as company requests.
      Priority Rules:
      - High: Critical issues causing immediate work disruption.
      - Medium: Issues requiring action but not immediately critical.
      - Low: General inquiries or non-urgent requests.
      - Do not classify routine salary corrections as High
        unless there is clear urgency.

    Request: {text}
    """

    response = chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        format="json"
    )

    return json.loads(response.message.content)