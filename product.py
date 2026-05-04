
from dbconnection import cur_obj,cur_obj_conn
class product:
        def create_table(self):
            tablecreation=""" create table if not exists products(
            product_id int primary key auto_increment,
            name varchar(30) not null,
            price decimal(10,2) not null,
            stock int)"""
            cur_obj.execute(tablecreation)
        def add_product(self,name,price,stock):
            self.create_table()
            query="insert into products(name,price,stock)values(%s,%s,%s)"
            cur_obj.execute(query,(name,price,stock))
            cur_obj_conn.commit()
            print("product added")
        def view_product(self):
             cur_obj.execute("select * from products")
             for row in cur_obj.fetchall():
                  print(row)

             
        
