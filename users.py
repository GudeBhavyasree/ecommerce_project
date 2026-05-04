
from dbconnection import cur_obj,cur_obj_conn
class users:
    def create_table(self):
        tablecreation = """
        CREATE TABLE IF NOT EXISTS users(
            user_id INT PRIMARY KEY AUTO_INCREMENT,
            user_name VARCHAR(50) NOT NULL,
            email VARCHAR(50) UNIQUE NOT NULL,
            password VARCHAR(50) NOT NULL
        )
        """
        cur_obj.execute(tablecreation)
    def signup(self,name,email,password):
        self.create_table()
        query="insert into users(user_name,email,password)values(%s,%s,%s)"
        cur_obj.execute(query, (name, email, password))
        cur_obj_conn.commit()
        print("Signup Successful")
    def login(self,email,password):
        query="SELECT * FROM users WHERE email=%s AND password=%s"
        cur_obj.execute(query,(email,password))
        user=cur_obj.fetchone()
        if user:
            print("login successful")
            return user[0]
        else:
            print("invalid credentials")








        
