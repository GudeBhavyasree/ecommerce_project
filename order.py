
from dbconnection import cur_obj,cur_obj_conn
class order:
    def create_table(self):
        tablecreation="""
        create table if not exists orders(
        order_id int primary key auto_increment,
        user_id INT,
        product_id INT,
        quantity INT,
        total_price DECIMAL(10,2),
        status VARCHAR(20),
        FOREIGN KEY (user_id) REFERENCES users(user_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id))"""
        cur_obj.execute(tablecreation)
    def add_cart(self,user_id,product_id,quantity):
        self.create_table()
        cur_obj.execute("select price,stock from products where product_id=%s",(product_id,))
        product = cur_obj.fetchone()
        if product:
            price,stock=product
            if stock >= quantity:
                total = price * quantity
                query="""
                INSERT INTO orders(user_id,product_id,quantity,total_price,status)
                VALUES(%s,%s,%s,%s,'Cart')
                """
                cur_obj.execute(query,(user_id, product_id, quantity, total))
                print("Added to Cart")
            else:
                print("Insufficient stock")
        else:
            print("Product not found")
    def view_cart(self, user_id):
        query = "SELECT * FROM orders WHERE user_id = %s AND status = 'cart'"
        cur_obj.execute(query, (user_id,))
        result = cur_obj.fetchall()
        if not result:
            print("Your cart is empty")
        else:
            print("\n--- Your Cart ---")
            for row in result:
                print(f"OrderID: {row[0]}, ProductID: {row[2]}, Quantity: {row[3]}")
    def place_order(self,user_id):
        query="""
        SELECT order_id, product_id, quantity FROM orders
        WHERE user_id=%s AND status='Cart'"""
        cur_obj.execute(query,(user_id,))
        items = cur_obj.fetchall()
        if not items:
            print("Cart is empty")
            return
        for order_id, product_id, quantity in items:
            query="SELECT stock FROM products WHERE product_id=%s"
            cur_obj.execute(query,(product_id,))
            stock = cur_obj.fetchone()[0]
            if stock >= quantity:
                cur_obj.execute("""
                UPDATE products SET stock = stock - %s
                WHERE product_id=%s
                """, (quantity, product_id))
                cur_obj.execute("""
                UPDATE orders SET status='Placed'
                WHERE order_id=%s
                """, (order_id,))
            else:
                print(f"Not enough stock for product {product_id}")
        cur_obj_conn.commit()
        print("Order Placed Successfully")
    def cancel_order(self,order_id):
        cur_obj.execute("""
        UPDATE orders SET status='Cancelled'
        WHERE order_id=%s
        """, (order_id,))
        cur_obj_conn.commit()
        print("Order Cancelled")
    def payment_history(self,user_id):
        cur_obj.execute("""
        SELECT * FROM orders 
        WHERE user_id=%s AND status='Placed'
        """, (user_id,))
        for row in cur_obj.fetchall():
            print(row)
        





