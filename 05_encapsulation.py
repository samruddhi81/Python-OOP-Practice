#Encapsulation
#Types of encapsulation: Private,Public,Protected
#Inside a class, use self.__salary to access the private-style attribute. You don't need to use its mangled name inside the class.
class Employee:
    def __init__(self,name,salary):
        self.name=name  #Type: Public: self.name — accessible from outside the class.
        self.__salary=salary    #Type: Private-style: self.__salary — triggers name mangling.
        #Protected-style: self._name — conventionally intended for internal use and subclasses.
    def display_details(self):
        print("Name: ",self.name,"\tSalary: ",self.__salary)

    def get_salary(self):   #Getter: retrieves an attribute's value.
        return self.__salary
    
    def set_salary(self,new_salary):    #Setter: modifies an attribute's value, potentially with validation.
        if new_salary>0:
            self.__salary=new_salary
            print("New Salary: ",self.__salary)
        else:
            print("Invalid")

employee1=Employee("Amit",70000)
employee1.display_details()
employee1.set_salary(120000)
employee1.set_salary(-5000)
print(employee1.get_salary())
