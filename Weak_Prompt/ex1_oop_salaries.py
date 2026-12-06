
class Employee:
    def __init__(self, name, hours):
        self.name = name
        self.hours = hours

    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return self.hours * 25 + 500
    

class PartTimeEmployee(Employee):
    def calculate_salary(self):
        return self.hours * 20


# Create employees
employees = [
    FullTimeEmployee("Ahmad", 160),
    PartTimeEmployee("Sarah", 80),
    FullTimeEmployee("Omar", 150)
]


# Calculate and print salaries
for emp in employees:
    print(emp.name, emp.calculate_salary())
