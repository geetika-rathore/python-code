# # f=open('read.txt','r')
# # print("Filename:", f.name)
# # print("Mode:", f.mode)
# # print("Is Closed?", f.closed)
# # content=f.read()
# # print(content)
# # f.close()
# # print("Is Closed?", f.closed)

# try:
#     with open('read.txt','+a') as file:
#         file.write("\nadd new things\n")
#         file.write("end of file")
# finally:
#     file.close()

# print("file updated successfully!")
# import datetime
# from datetime import date
# import time

# # Returns the number of seconds since the
# # Unix Epoch, January 1st 1970
# print(time.time())  



# 25 nov 2025
# ans=open('read.txt')
# print(ans.read())
# wrt=open('read.txt','+a')
# wrt.write("new line gonna be add")
# print(ans.read())

# with open('read.txt','w+') as file:
#     file.write('end of file\n')
# print("lines are added")
try:
    with open('read.txt',"w+") as file:
        content  = file.read()
        print(content)
    
finally:
    file.close()
    print("content is added in file")


























