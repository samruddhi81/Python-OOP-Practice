#Instance variablen is different for each object.
#Class variable is shared by both objects
class Employee:
    company="Tech Solution"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
employee1=Employee("Amit",30000)
employee2=Employee("Neha",45000)
print("List of employee's: ")
print(f"Name: \t\tSalary: \tCompany:\n{employee1.name}\t\t{employee1.salary}\t\t{employee1.company}\n{employee2.name}\t\t{employee2.salary}\t\t{employee2.company}")
Employee.company="NextGen Technologies"
print("Updated List: ")
print(f"Name: \t\tSalary: \tCompany:\n{employee1.name}\t\t{employee1.salary}\t\t{employee1.company}\n{employee2.name}\t\t{employee2.salary}\t\t{employee2.company}")