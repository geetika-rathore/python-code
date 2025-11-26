#list
myList=[10,20,30,10,10]
print(myList)
print(type(myList))

myList.append(40)
# print(myList)
# myList.clear()
print(myList)
print(myList.count(10))

myList.extend('2')
print(myList)

myList.insert(-1,90)
print(myList)

myList.remove(myList[-1])
myList.sort()
print(myList)


# a=[]
# for i in range(1,6):
#     a.append(2 * i)
# print(a)

del myList[5]
print(myList)

#tuple
tup = (1, 2, 3, 4, 5)

a, *b, c = tup

print(a) 
print(b) 
print(c)