#Abstraction: Hidding implementation details and showing only essential functionality
from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass
class Square(Shape):
    def __init__(self,side_length):
        self.side_length=side_length
    def calculate_area(self):
        return self.side_length**2
class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def  calculate_area(self):
        return self.length*self.breadth
squ=Square(4)
rec=Rectangle(2,4)

print("Area of square: ",squ.calculate_area())
print("Area of rectangle: ",rec.calculate_area())