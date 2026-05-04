
from dbconnection import cur_obj, cur_obj_conn
from users import users
from product import product
from order import order
def main():
    u = users()
    p = product()
    o = order()
    user_id = None
    while True:
        print("\n--- WELCOME TO E-COMMERCE ---")
        print("1. Signup")
        print("2. Login")
        print("3. Exit")
        choice = int(input("Enter choice: "))
        if choice == 1:
            name = input("Enter name: ")
            email = input("Enter email: ")
            password = input("Enter password: ")
            u.signup(name, email, password)
        elif choice == 2:
            email = input("Enter email: ")
            password = input("Enter password: ")
            user_id = u.login(email, password)
            if user_id:
                print("Login Successful!")
                break
            else:
                print("Invalid credentials")
        elif choice == 3:
            print("Thank you!")
            return
        else:
            print("Invalid choice")
    while True:
        print("\n--- E-COMMERCE MENU ---")
        print("1. Add Product")
        print("2. View Products")
        print("3. Add to Cart")
        print("4. View Cart")
        print("5. Place Order")
        print("6. Cancel Order")
        print("7. Payment History")
        print("8. Logout")
        choice = int(input("Enter choice: "))
        if choice == 1:
            name = input("Enter product name: ")
            price = float(input("Enter price: "))
            stock = int(input("Enter stock: "))
            p.add_product(name, price, stock)
        elif choice == 2:
            p.view_product()
        elif choice == 3:
            product_id = int(input("Enter product id: "))
            quantity = int(input("Enter quantity: "))
            o.add_cart(user_id, product_id, quantity)
        elif choice == 4:
            o.view_cart(user_id)
        elif choice == 5:
            o.place_order(user_id)
        elif choice == 6:
            order_id = int(input("Enter order id to cancel: "))
            o.cancel_order(order_id)
        elif choice == 7:
            o.payment_history(user_id)
        elif choice == 8:
            print("Logged out successfully!")
            main()   # restart app
            break
        else:
            print("Invalid choice")
main()

