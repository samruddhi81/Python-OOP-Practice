class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self,new_salary):
        if new_salary>0:
            self.__salary=new_salary
        else:
            print("Invalid Salary")
    def display_details(self):
        print("Name:",self.name,"\tSalary:",self.salary)

employee1 = Employee("Amit", 70000) #Create object employee1

employee1.display_details() # Call method

employee1.salary = 90000    #Calls setter
employee1.display_details()

employee1.salary = -5000    #Calls setter
employee1.display_details()

print("Final salary:", employee1.salary)    #Calls getter