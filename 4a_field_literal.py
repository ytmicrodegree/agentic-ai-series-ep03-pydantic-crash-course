from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class User(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=0, le=120)
    role: Literal["admin", "student"] = "student"

try:
    User(name="A", age=200, role="boss")
except ValidationError as e:
    print(e.error_count(), "errors")
    print(e)
