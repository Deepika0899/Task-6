# Base Class
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary


# Regular Employee
class RegularEmployee(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.bonus


# Contract Employee
class ContractEmployee(Employee):
    def __init__(self, name, hourly_rate, hours):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


# Manager
class Manager(Employee):
    def __init__(self, name, salary, incentive):
        super().__init__(name, salary)
        self.incentive = incentive

    def calculate_salary(self):
        return self.salary + self.incentive


# Example
employees = [
    RegularEmployee("Alice", 50000, 5000),
    ContractEmployee("Bob", 500, 100),
    Manager("Charlie", 80000, 20000)
]

for emp in employees:
    print(emp.name, "Salary:", emp.calculate_salary())