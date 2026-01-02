from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self, name):
        self.name = name
    @abstractmethod
    def calculate_salary(self):
        pass
class Intern(Employee):
    def __init__(self, name, stipend):
        super().__init__(name)
        self.stipend = stipend
    def calculate_salary(self):
        return self.stipend
class FullTimeEmployee(Employee):
    def __init__(self, name, basic, bonus):
        super().__init__(name)
        self.basic = basic
        self.bonus = bonus
    def calculate_salary(self):
        return self.basic + self.bonus
class ContractEmployee(Employee):
    def __init__(self, name, hours, rate):
        super().__init__(name)
        self.hours = hours
        self.rate = rate
    def calculate_salary(self):
        return self.hours * self.rate
intern = Intern("Jharana", 1000)
fte = FullTimeEmployee("Kyurisha", 5000, 500)
contract = ContractEmployee("Abantika", 40, 50)
print(f"Name:{intern.name}\t Salary:{intern.calculate_salary()}")
print(f"Name:{fte.name}\t Salary:{fte.calculate_salary()}")
print(f"Name:{contract.name}\t Salary:{contract.calculate_salary()}")
