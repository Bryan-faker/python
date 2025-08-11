import mysql.connector

# 创建数据库连接
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="test123",
    database="drms"
)

# Open database connection

cursor = db.cursor()
query = "select size from trade where id=1"
cursor.execute(query)
result = cursor.fetchall()
print(result)