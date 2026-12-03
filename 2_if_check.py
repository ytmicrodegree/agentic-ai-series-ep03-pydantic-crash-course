def insert_data(name, age):
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    if not isinstance(age, int):
        raise TypeError("age must be an integer")
    print(name)
    print(age)

insert_data("Mani", "thirty")
