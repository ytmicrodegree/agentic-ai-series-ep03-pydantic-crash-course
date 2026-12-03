import json
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

raw = '{"name": "Ravi", "age": 25}'
user = User.model_validate_json(raw)
print(user)
print(user.model_dump())
print(user.model_dump_json())
print(json.dumps(User.model_json_schema(), indent=2))
