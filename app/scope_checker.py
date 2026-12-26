import json
from ollama import chat

def check_scope(text: str) -> bool:
    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a company request validator.

                Decide whether the message contains
                a clear, actionable workplace request.

                WORK: A request regarding company operations,
                IT, Finance, HR, or workplace services.                and requests to Finance or HR are workplace requests.
                - Classify based on meaning, including Arabic requests.
                - Do not reject a clear workplace request.
                - Employee salary, attendance allowances, payroll errors,
                NOT_WORK: Greetings, casual conversations,
                personal statements, or unrelated messages.

                UNCERTAIN: Insufficient information.
                
                Never invent context.
                Return only JSON with a scope field.
                """
            },
            {"role": "user", "content": text}
        ],
        format="json",
        options={"temperature": 0}
    )

    try:
        result = json.loads(response.message.content)
        return result.get("scope") == "WORK"
    except (ValueError, TypeError):
        return False