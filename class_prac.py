# class MyFriend:
#     _name = "Geet"
#     designation="Developer"
#     def __init__(self):
#          print(f"{self._name} + {self.designation}")

#     def getName(self,_name,designation):
#         self._name = _name
#         self.designation = designation
#         print("{} is {}".format(_name,designation))
    
# class HerFriend(MyFriend):
#     def __init__(self):
#         super().__init__()

# me = MyFriend()
# you = HerFriend()
# me.getName("priya","salesforce dev")


## Polymorphism
#compile time polymorphism
class getsum:
    def add(self, *args):
        total =0
        for num in args:
            total+=num
        return total

ss = getsum()
print(ss.add(1,2,3,4,5))

# run time polymorphism
class family:
    def namefamily(self):
        return "Its joint one"

class family2(family):
    def namefamily(self):
        return "It is nuclear family"
    
print(family().namefamily()) #family() creates an object. You're still creating an object, just not storing it.
print(family2().namefamily())

# Duck typing as we have same function name so calling from defining function
class Animal:
    def speak(self):
        return "Base Animal Class"

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meaw"

def get_Sound_animal(animal):
    return animal.speak()

print(get_Sound_animal(Animal()))
print(get_Sound_animal(Dog()))
print(get_Sound_animal(Cat()))


#operator overloading
class Calculation:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    
    def __add__(self,other):
        return Calculation(self.a + other.a , self.b + other.b)
    
    def __sub__(self,other):
        return Calculation(other.a - self.a , other.b - self.b)
    
    def __mul__(self,other):
        return Calculation(self.a * other.a , self.b * other.b)
    
    def __eq__(self,other):
        return self.a == other.a , self.b == other.b

    def __str__(self):
        return f"prints({self.a},{self.b})"

p1 = Calculation(1,2)
p2 = Calculation(3,4)
p3= p1 + p2
p4 = p2 - p1
p5 = p1 * p2
print(p3)
print(p4)
print(p5)
print(p1==p2)
    


