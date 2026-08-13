import mysql.connector 

connector = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "root",
            database = "sample_db"
)

if connector.is_connected():

    print("databse connected")

cursor = connector.cursor()

# cursor.execute("select * from employee")

# rows = cursor.fetchall()

# print(rows)

# for i in rows:

#     print(i)

cursor.execute("select location,count(*) from employee group by location")

rows = cursor.fetchall()

for i in rows:

    print(i)

cursor.close()

connector.close()