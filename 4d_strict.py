from pydantic import BaseModel, ValidationError

class User(BaseModel, strict=True):
    name: str
    age: int

try:
    User(name="Mani", age="30")
except ValidationError as e:
    print(e)
