class Employee:
    
    def __init__(self, first, last, pay):
        self.first=first
        self.last=last
        self.email=first + '.' + last + "@ywork.ai"
        self.pay=pay

    def fullname(self):
        return "{} {}".format(self.first, self.last)

emp_1=Employee("Karan", "Sharma", 30000)
emp_2=Employee("Aryan", "Joshi", 30290)

print(emp_1.fullname())
print(emp_2.pay)

# emp_1.first="Yogi"
# emp_1.last="Joshi"
# emp_1.email="Yogi.Joshi@ywok.ai"
# emp_1.pay= 50000509

# emp_2.first="Test"
# emp_2.last="user"
# emp_2.email="Test.user@ywok.ai"
# emp_2.pay= 30

print(emp_1.email)
print(emp_2.email)