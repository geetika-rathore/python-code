import mysql.connector #type:ignore

# Connecting from the server
conn = mysql.connector.connect(user = 'root',
                               host = 'localhost',
                               password = 'geetika05',
                               database = 'college'
                              )


# query = "INSERT INTO STUDENTS(NAME, ROLL_NO, AGE) VALUES (%s, %s, %s)"
# val = ("geetika", 1, 22)
query="select * from students"
objcursor = conn.cursor()
# objcursor.execute(query, val)
objcursor.execute(query)

# # Commit the transaction
# conn.commit()

# print(objcursor.rowcount, "record inserted.")

myresult=objcursor.fetchall()

for x in myresult:
    print(x)

# Close connections
objcursor.close()
conn.close()
