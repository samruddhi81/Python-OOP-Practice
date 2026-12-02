class Car:  #Class-blueprint
    def __init__(self, brand):
        self.brand=brand
    def start(self):    #Function in class is called as method
        #self refers to the current object that is calling the method.
        print(f"{self.brand} is starting")
car1=Car("BMW")  #Object1 created
car2=Car("Toyota")  #Object2 created
car1.start()    #Call method start() using object1
car2.start()    #Call method start() using object2

class Student:
    def introduce(self):
        print("Hello, I am a student.")
student1=Student()
student2=Student()
student1.introduce()
student2.introduce()
