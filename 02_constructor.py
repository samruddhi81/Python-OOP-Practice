class Mobile:
    def __init__(self,brand,price): #__init__() is a special method called automatically when an object is created. It initializes the object's attributes.
        self.brand=brand
        self.price=price    
#brand is a parameter that receives the value.
#self.brand is an instance variable that stores the value in the current object

mobile1=Mobile("Samsung",20000) #Created Object1
mobile2=Mobile("Apple",70000)   #Created Object2
print("The Mobile Brand and Price are: ")
print("Brands: \n",mobile1.brand,"\n",mobile2.brand)
print("Prices: \n",mobile1.price,"\n",mobile2.price)