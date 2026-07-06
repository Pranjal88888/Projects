class User:
    def __init__(self, name, age):
        self.name=name
        self.age=age

def serialize_user(user):

    return{
        "name": user.name,
        "age": user.age
    }

user=User("Pranjal")