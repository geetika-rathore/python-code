# # Function Decorator
# def decorator(func):
#     def wrapper():
#         print("Before")
#         func()
#         print("After")

#     return wrapper


# @decorator
# def greet():
#     print("Hello !")

# greet()


# # Method Decorator (Inside Class)
# def class_deco(func):
#     def wrapp(self,*args, **kargs):
#         print("Before !")
#         result=func(self,*args,**kargs)
#         print("After !")
#         return result
#     return wrapp


# class MyClass:
#     @class_deco
#     def say(self,a,b,c):
#         print(a+b)
#         print(c)
    


# obj=MyClass()
# obj.say(2,3,{"c":1}) # type: ignore


# #Class Decorator
# def add_class_name(cls):
#     cls.class_name = cls.__name__
#     return cls

# @add_class_name
# class Person:
#     pass

# print(Person.class_name)  # Person


# ## Built-in Decorator
# #@staticmethod

# class classStatic:
#     @staticmethod
#     def add(a,b):
#         return a+b
    

# print(classStatic.add(2,3))


# #@classmethod
# class Employee:
#     raise_amount = 1.05

#     @classmethod
#     def set_raise(self, amt):
#         self.raise_amount = amt

# Employee.set_raise(1.10)
# print(Employee.raise_amount)  # 1.1


class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property   # getter
    def radius(self):
        return self._radius

    @radius.setter   # setter
    def radius(self, value):
        if value >= 0:
            self._radius = value
        else:
            raise ValueError("Radius cannot be negative")

    @property   # derived property
    def area(self):
        return 3.14 * (self._radius ** 2)

c = Circle(5)
print(c.radius)   # ✅ looks like attribute, but calls getter → 5
c.radius = 10     # ✅ looks like assignment, but calls setter
print(c.area)     # ✅ auto-calculated → 314.0
