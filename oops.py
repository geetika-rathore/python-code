# # import python_basic
# # class Animal:
# #     __age=10
# #     def __init__(self):
# #         print("Default One!")

# #     def __init__(self,name,Color):
# #         self.name=name
# #         self.Color=Color

# #     def getDetails(self):
# #         print(f'{self.name} is {self.Color} and {self.__age}')

# # class Dog(Animal):
# #     def __init__(self,name,color,gender):
# #         super().__init__(name,color)
# #         self.gender=gender
    
# #     def genderId(self):
# #         self.getDetails()
# #         print(f'and gender {self.gender}')


# # obj= Animal("sheeru","Golden")
# # obj2=Dog("Goldie","Black","Male")
# # obj2.genderId()
# # print(obj2.name)
# # print(obj2.gender)
# # print(obj2.Color)

# # import random
# # print(random.randint(1, 10))
# # print(python_basic.sayHello("Veer"))


# # Parent Class
# class Dog:
#     def sound(self):
#         print("dog sound")  # Default implementation

# # Run-Time Polymorphism: Method Overriding
# class Labrador(Dog):
#     def sound(self):
#         print("Labrador woofs")  # Overriding parent method

# class Beagle(Dog):
#     def sound(self):
#         print("Beagle Barks")  # Overriding parent method

# # Compile-Time Polymorphism: Method Overloading Mimic
# class Calculator:
#     def add(self, a, b=0, c=0):
#         return a + b + c  # Supports multiple ways to call add()

# # Run-Time Polymorphism
# dogs = [Dog(), Labrador(), Beagle()]
# for dog in dogs:
#     dog.sound()  # Calls the appropriate method based on the object type


# # Compile-Time Polymorphism (Mimicked using default arguments)
# calc = Calculator()
# print(calc.add(5, 10))  # Two arguments
# print(calc.add(5, 10, 15))  # Three arguments





# Class and Object
class Grp:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def show(self):
        print(f"{self.name} is {self.age} years old only!")


a=Grp("Radhe",25)
a.show()


# Inheritance
class Mobile:
    def __init__(self):
        pass

    def sound(self):
        print("I am Base Class")
    
class Moto(Mobile):
    def sound(self):
        print("Derived Class is here")

a = Moto()
a.sound()



