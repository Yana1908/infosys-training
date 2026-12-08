
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def describe(self):
        print(self.color, self.brand)

car1 = Car("Toyota", "red")
car2 = Car("Honda", "blue")

car1.describe()
car2.describe()

print(car1.brand)


# class Human:
#     def __init__(self,age,name):
#         self.age=age
#         self.name=name
#     def display_info(self):
#         tarzan=Human(21,"yyy")
#         print("Namw"(self.name))
#         print("age:"(self.age))
# print(Human)
# print(display_info())    


class Human:
    def __init__(self, age, name):
        self.age = age
        self.name = name

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)


tarzan = Human(21, "yyy")

tarzan.display_info()

print(tarzan)
print(tarzan.name)




class Car:
    def __init__(self, model, brand, fuel_type, price):
        self.model = model
        self.brand = brand
        self.fuel_type = fuel_type
        self.price = price

    # Method 1: Display car details
    def display_details(self):
        print("Model:", self.model)
        print("Brand:", self.brand)
        print("Fuel Type:", self.fuel_type)
        print("Price:", self.price)

    def calculate_discount(self, discount):
        final_price = self.price - (self.price * discount / 100)
        print("Price after discount:", final_price)



car1 = Car("Fortuner", "Toyota", "Diesel", 4000000)

# Calling methods
car1.display_details()
car1.calculate_discount(10)


#Inhertance 
class flyer:
    def fly(self):
        print("flying")
class Swimmer:
    def swim(self):
        print("Swimming")
class Duck(Flyer,Swimmer):
    pass
d=Duck()
d.fly()
d.swim()                



