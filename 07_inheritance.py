#Inheritance allows one class to acquire the attributes and methods of another class.
#In simple words, a child class can reuse code from a parent class instead of writing everything again.
#Types of inheritance
'''
Single inheritance : One child inherits from one parent.
Multiple inheritance : One child inherits from multiple parents.
Multilevel inheritance : A child inherits from a class that itself inherits from another class.
Hierarchical inheritance : Multiple child classes inherit from one parent.
Hybrid inheritance : A combination of inheritance types.'''
#Single Inheritance
class Vehicle:  #Parent Class
    def start(self):
        print("Vehicle is starting.")
class Car(Vehicle): #Child class inherit from parent class vehicle
    def drive(self):
        print("Car is moving.\n")
car1=Car()
car1.start()
car1.drive()
#Multiple Inheritance
class Father:   #Parent Class
    def father_skill(self):
        print("Father: Driving")

class Mother:   #Parent Class
    def mother_skill(self):
        print("Mother: Cooking")

class Child(Father,Mother): #Child Class inherit from parent class Father and Mother
    def child_skill(self):
        print("Child: Programming\n")
child1=Child()
child1.father_skill()
child1.mother_skill()
child1.child_skill()
#Multilevel inheritance
class Animal:   #Parent class(Grand Parent)
    def eat(self):
        print("Animal is eating")
class Dog(Animal):  #Child class inherit from parent class Animal(Parent)
    def bark(self):
        print("Dog is barking")
class Puppy(Dog):   #Child class inherit from parent class Dog(Child)
    def weeps(self):
        print("Puppy is crying\n")
puppy1=Puppy()
puppy1.eat()
puppy1.bark()
puppy1.weeps()

#Hierarchical inheritance
class Device:
    def power_on(self):
        print("Device is powered on")
class Laptop(Device):
    def code(self):
        print("Laptop is used for coding")
class Mobile(Device):
    def call(self):
        print("Mobile is making a call\n")
laptop=Laptop()
laptop.power_on()
laptop.code()

mobile=Mobile()
mobile.power_on()
mobile.call()

#Hybrid inheritance
class Person:
    def identify(self):
        print("I am a person")
class HybridFather(Person):   #Parent Class
    def father_skill(self):
        print("Father: Driving")

class HybridMother(Person):   #Parent Class
    def mother_skill(self):
        print("Mother: Cooking")

class HybridChild(Father,Mother): #Child Class inherit from parent class Father and Mother
    def child_skill(self):
        print("Child: Programming\n")
child2=Child()
child2.identify()
child2.father_skill()
child2.mother_skill()
child2.child_skill()

#Method Overriding with super()
class Machine:
    def operate(self):
        print("Machine is operating")
class WashingMachine(Machine):
    def operate(self):
        super().operate()
        print("Washing machine is running\n")
machine1=WashingMachine()
machine1.operate()

