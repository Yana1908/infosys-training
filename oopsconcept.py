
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


