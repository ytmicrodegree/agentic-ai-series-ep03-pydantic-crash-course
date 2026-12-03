from pydantic import BaseModel, Field, field_validator

class Address(BaseModel):
    city: str
    pin: str = Field(pattern=r"^\d{6}$")

class User(BaseModel):
    name: str
    age: int
    address: Address

    @field_validator("name")
    @classmethod
    def clean_name(cls, v):
        return v.strip().title()

user = User(name="  mani  ", age=30, address={"city": "Bengaluru", "pin": "560001"})
print(user)
print(user.address.city)
