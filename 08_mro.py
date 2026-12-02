#MRO (Method Resolution Order) in Python
class Teacher:
    def work(self):
        print("Teacher is teaching")
class Engineer:
    def work(self):
        print("Engineer is developing")
class Person(Engineer,Teacher):
    pass
person1=Person()
person1.work()