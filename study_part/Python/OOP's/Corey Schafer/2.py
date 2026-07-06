class Employee:

    num_of_emps=0
    raise_amount=1.04
    
    def __init__(self, first, last, pay):
        self.first=first
        self.last=last
        self.email=first + '.' + last + "@ywork.ai"
        self.pay=pay

        Employee.num_of_employee += 1

    def fullname(self):
        return "{} {}".format(self.first, self.last)

    def apply_raise(self):
        self.pay=int(self.pay * Employee.raise_amount)

print(Employee.num_of_emps)

emp_1=Employee("Karan", "Sharma", 30000)
emp_2=Employee("Aryan", "Joshi", 30290)

print(Employee.num_of_emps)

# print(Employee.__dict__)

# Employee.raise_amount=1.05

# print(emp_1.pay)
# emp_1.apply_raise()
# print(emp_1.pay)

