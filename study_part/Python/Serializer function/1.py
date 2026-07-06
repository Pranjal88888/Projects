class User:
    def __init__(self, name, age):
        self.name=name
        self.age=age

user = User("Pranjal", 30)

serialized={
    "name": user.name,
    "age": user.age
}

print(serialized)
