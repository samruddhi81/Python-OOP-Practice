from abc import ABC,abstractmethod
class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
class FullTimeEmployee(Employee):
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
    @property
    def salary(self):
        return self.__salary
    def calculate_salary(self):
        return self.salary
        
employee1=FullTimeEmployee("Amit",50000)
employee2=FullTimeEmployee("Rahul",65000)
employee1.calculate_salary()
employee2.calculate_salary()
print("Employee: ",employee1.name,"\nMonthly Salary: ",employee1.calculate_salary(),"\n")
print("Employee: ",employee2.name,"\nMonthly Salary: ",employee2.calculate_salary(),"\n")
total_salary = employee1.calculate_salary() + employee2.calculate_salary()
print("Total salary:", total_salary)