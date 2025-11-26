import numpy as np
nums=np.array([1,2,3,4,5])
print(nums[nums%2==0])
print(nums)
print(nums * 2)
print(nums ** 2)
print(nums[-1])
a1_zeros = np.zeros((3, 3))
a2_ones = np.ones((2, 2))
a3_range = np.arange(0, 10, 2)

print(a1_zeros)
print(a2_ones)
print(a3_range)

x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

# Addition
add = x + y  
print("Addition:",add)
# Subtraction
subtract = x - y 
print("substration:",subtract)

# Multiplication
multiply = x * y 
print("multiplication:",multiply)

# Division
divide = x / y  
print("division:", divide)

# set alias names for dtypes
dtypes = [('name', 'S10'), ('grad_year', int), ('cgpa', float)]

# Values to be put in array
values = [('Hrithik', 2009, 8.5), ('Ajay', 2008, 8.7), 
           ('Pankaj', 2008, 7.9), ('Aakash', 2009, 9.0)]
           
# Creating array
arr = np.array(values, dtype = dtypes)
print ("\nArray sorted by names:\n",
            np.sort(arr, order = 'name'))
            
print ("Array sorted by graduation year and then cgpa:\n",
                np.sort(arr, order = ['grad_year', 'cgpa']))



arr = np.array([1, 2, 3, 4, 5])
x = arr.copy()
y = arr.view()
arr[0] = 42

print(arr)
print(x)

#Check if Array Owns its Data
print(x.base)
print(y.base)

arr2 = np.array([1, 2, 3, 4, 5, 6, 7])

newarr = np.array_split(arr2, 4)

print(newarr)

arr1 = np.array([1, 2, 3, 4, 5, 4, 4])
x = np.where(arr1 == 4)

print(x)

from numpy import random

x = random.choice([3, 5, 7, 9], size=(3, 5))

print(x)