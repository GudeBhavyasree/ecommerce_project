
import mysql.connector
cur_obj_conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345",
    database="ecommerce"
    )
cur_obj=cur_obj_conn.cursor()
print(cur_obj_conn)
