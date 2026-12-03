from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user = User(name="Mani", age="30")
print(user)
print(type(user.age))
