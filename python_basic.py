# initializing number
a = 4
# b = 0
b = 2

# using assert to check for 0
print("The value of a / b is : ")
assert b != 0 , "Zero Division Error"
print(a / b)


# nonlocal
'''Why use nonlocal ?
In Python, variables have different scopes:

Local Scope: Variables defined inside a function.
Enclosing Scope: Variables in an enclosing function but not global.
Global Scope: Variables declared at the top level of the script.
Built-in Scope: Names preassigned in Python.'''
def outer():
    message = "Hello"
    
    def inner():
        nonlocal message  # Reference the enclosing variable
        message = "Hello, Python!"  # Modify it
        print("Inside inner:", message)
    
    inner()
    print("Inside outer:", message)

outer()


x, y = z = 1,"Python"
print(x) 
print(y) 
print(z) 

# Variables
a = 15
b = 4

# Addition
print("Addition:", a + b)  

# Subtraction
print("Subtraction:", a - b) 

# Multiplication
print("Multiplication:", a * b)  

# Division
print("Division:", a / b) 

# Floor Division
print("Floor Division:", a // b)  

# Modulus
print("Modulus:", a % b) 

# Exponentiation
print("Exponentiation:", a ** b)


a = 10
b = 4

print(a & b)		# 1010 & 0100 = 0000 = 0
print(a | b)		# 1010 | 0100 = 1110 = 14
print(~a)			# ~1010 = -11
print(a ^ b)		# 1010 ^ 0100 = 1110 = 14
print(a >> 1)		# 1010 >> 2 = 0010 = 2
print(a << 1)		# 1010 << 2 = 101000 = 40

#Membership operator
x = 24
y = 20
a = [10, 20, 30, 40, 50]

if (x not in a):
    print("x is NOT present in given list")
else:
    print("x is present in given list")

if (y in a):
    print("y is present in given list")
else:
    print("y is NOT present in given list")

#Identity operator -> compare memory location of two objects
a = 10
b = 20
c = a

print(a is not b)
print(a is b)
print(a is c)


#control statement
x = 9

# if statement
if x > 10:
    print("x is greater than 10")

# elif statement
elif x == 10:
    print("x is equal to 10")

# else statement
else:
    print("x is less than 10")


# Function
#default argument
def sayHello(name="Geet"):
    print('Hello',name)

sayHello()
sayHello("Siya")

#Variable Length Arguments
def stuList(*names):
    for i in names:
        print(i)

stuList('A','B','C')

#lambda function
is_even=lambda x:x %2==0
print(is_even(10))
print(is_even(7))

#lambda with comprehension
nums=[1,2,3,4]
squares=[(lambda x:x**2)(x) for x in nums]
print(squares)

#chaining
double = lambda x: x * 2
increment = lambda x: x + 1
combined = lambda x: increment(double(x))

print(combined(3))  # (3*2) + 1 = 7

#using lambda with filter
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4, 6, 8]


#using lambda with map
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

#using reduce
from functools import reduce
redArr=[1,2,3,4,5]
product = reduce(lambda x, y: x * y, redArr)
print('product -> ',product)  # 120 (1*2*3*4*5)

'''len(): Returns the length of the string.
upper(): Converts to uppercase.
lower(): Converts to lowercase.
strip(): Removes leading and trailing spaces.
replace(old, new): Replaces substring old with new.'''
s1 = "GeeksforGeeks"
s2 = " Hi Geek! "
print(len(s1))
print(s1.upper())
print(s2.lower())
print(s2.strip())
result=s1.replace("GeeksforGeeks","GFG")
print(result)


#Formatting string
naam="Geetika"
age=22
print(f'{naam} and age: {age}')







