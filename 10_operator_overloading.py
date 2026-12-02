#Operator Overloading: use + between two objects

class Product:
    def __init__(self,price):
        self.price=price
    def __add__(self, other):   #price1.__add__(price2)
        #self calls price1 and other calls price2
        return self.price+other.price
price1=Product(500)
price2=Product(700)
print("Total price: ",price1+price2)