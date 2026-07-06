class Student:
    school = "ABC School"      # Class variable

    def __init__(self, name):
        self.name = name       # Instance variable
        
s1 = Student("Pranjal")
s2 = Student("Rahul")

print(s1.name)
print(s2.school)
