
from abc import ABC, abstractmethod


# ==========================================
# 1. Abstract Base Class
# ==========================================

class Employee(ABC):
    """Base class defining the common employee interface."""

    def __init__(self, name: str, hours: int):
        self.name = name
        self.hours = hours

    @abstractmethod
    def calculate_salary(self) -> float:
        """Each employee type must implement its salary calculation."""
        pass


# ==========================================
# 2. Full-Time Employee
# ==========================================

class FullTimeEmployee(Employee):
    """Represents a full-time employee."""

    def calculate_salary(self) -> float:
        return self.hours * 25 + 500


# ==========================================
# 3. Part-Time Employee
# ==========================================

class PartTimeEmployee(Employee):
    """Represents a part-time employee."""

    def calculate_salary(self) -> float:
        return self.hours * 20


# ==========================================
# 4. Payroll Service
# ==========================================

class PayrollService:
    """Responsible for processing employee payroll."""

    def calculate_payroll(self, employees: list[Employee]) -> list:
        return [
            (employee.name, employee.calculate_salary())
            for employee in employees
        ]


# ==========================================
# 5. Main Application
# ==========================================

def main():

    employees = [
        FullTimeEmployee("Ahmad", 160),
        PartTimeEmployee("Sarah", 80),
        FullTimeEmployee("Omar", 150)
    ]

    payroll_service = PayrollService()

    payroll_results = payroll_service.calculate_payroll(employees)

    for name, salary in payroll_results:
        print(name, salary)


if __name__ == "__main__":
    main()
