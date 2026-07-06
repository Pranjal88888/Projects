class Employee:

    num_of_emps=0
    raise_amt=1.04
    
    def __init__(self, first, last, pay):
        self.first=first
        self.last=last
        self.email=first + '.' + last + "@ywork.ai"
        self.pay=pay

        Employee.num_of_emps += 1

    def fullname(self):
        return "{} {}".format(self.first, self.last)

    def apply_raise(self):
        self.pay=int(self.pay * self.raise_amount)

    @classmethod
    def set_raise_amt(cls, amount):
        cls.raise_amt=amount

    @classmethod
    def from_string(cls, emp_str):
        first, last, pay = emp_str_1.split('-')
        return cls(first, last, pay)

emp_1=Employee("Karan", "Sharma", 30000)
emp_2=Employee("Aryan", "Joshi", 70000)

emp_str_1="John-Doe-30490"
emp_str_2="Steve-Harington-239208"
emp_str_3="Ana-De-93938"

new_emp_1=Employee.from_string(emp_str_1)

print(new_emp_1.email)
print(new_emp_1.pay)

# Employee.set_raise_amt(1.05)

# print(Employee.raise_amt)
# print(emp_1.raise_amt)
# print(emp_2.raise_amt)

