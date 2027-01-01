ALLOWED_ROUTES = {
    "employee": ["IT", "HR", "Finance", "General"],
    "guest": ["General"]
}

def authorize_route(user_role: str, department: str) -> bool:
    allowed = ALLOWED_ROUTES.get(user_role, [])
    return department in allowed