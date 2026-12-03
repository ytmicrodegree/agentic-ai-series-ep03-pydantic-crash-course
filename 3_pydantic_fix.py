from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

def insert_data(user: User):
    print(user.name)
    print(user.age)

insert_data(User(name="Mani", age=30))
insert_data(User(name="Mani", age="thirty"))
