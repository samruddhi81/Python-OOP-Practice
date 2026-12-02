#Polymorphism means one method name can have different behaviours depending on the object using it.
class Circle:
    def area(self):
        print("Calculating circle area")
class Rectangle:
    def area(self):
        print("Calculating rectangle area")
class Triangle:
    def area(self):
        print("Calculating triangle area")
#Different object using same method for different use
shapes=[Circle(),Rectangle(),Triangle()]  
for shape in shapes:
    shape.area()


    