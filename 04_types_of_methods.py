#Methods are functions declared inside the class
#An instance method uses self to access an individual object's data.
class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder  #instance variable
        self.balance=balance
    def display_balance(self):  #Instance Method
        print("Account holder name: ",self.account_holder,"\t","Balance: ",self.balance)
acc1=BankAccount("Rahul",50000)
acc2=BankAccount("Neha",70000)
acc1.display_balance()
acc2.display_balance()

#A class method works with class-level data and receives cls as its first parameter.
#We use the @classmethod decorator.
class Employee:
    company="Tech Solutions"    #class variable
    
    def __init__(self,name):    #self refers to current object
        self.name=name
    @classmethod    #@classmethod tell's Python that this is a class method.
    def change_company(cls,new_name):   #cls refers to class itself
        cls.company=new_name
        
employee1=Employee("Amit")
employee2=Employee("Neha")
print("Company Name: \n",employee1.company,"\n",employee2.company)
Employee.change_company("NextGen Technologies")
print("Updated Company Name: \n",employee1.company,"\n",employee2.company)

#A static method is a method inside a class that doesn't automatically receive self or cls
class Calculator:
    @staticmethod   #Tell's Python that this is static method
    def multiply(a,b):
        return a*b

print("Calculation: ",Calculator.multiply(5,4))



