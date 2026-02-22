from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str
USERS = [
    ("admin", "admin123", "Admin"),
    ("finance1", "finance123", "Finance"),
    ("hr1", "hr123", "HR"),
    ("engineer1", "eng123", "Engineering"),
    ("employee1", "emp123", "Employee"),
]

