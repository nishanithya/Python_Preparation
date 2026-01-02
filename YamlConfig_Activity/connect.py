import yaml
import mysql.connector
from datetime import date
with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

db = mysql.connector.connect(**config["mysql"])
cursor = db.cursor()
print("Database Connected")

def add():
    vname=input("Enter vegetable name:")
    price=float(input("Enter price per kg: "))
    status=input("Status:")
    query="insert into vegetable(vname,pricePerKg,status) values (%s,%s,%s)"
    cursor.execute(query,(vname,price,status))
    db.commit()
    print("Vegetable added")
def update_price():
    vname = input("Enter vegetable name to update price: ")
    new_price = float(input("Enter new price: "))
    query = "UPDATE vegetable SET pricePerKg=%s WHERE vname=%s"
    cursor.execute(query, (new_price, vname))
    db.commit()
    print("Price updated!\n")
def register():
    cname = input("Enter name: ")
    phone = input("Enter phone: ")
    address = input("Enter address: ")
    query = "INSERT INTO customer(cname, phone, address) VALUES (%s, %s, %s)"
    cursor.execute(query, (cname, phone, address))
    db.commit()
    print("Customer registered!\n")
def update_customer():
    cid = int(input("Enter customer ID: "))
    phone = input("New phone: ")
    address = input("New address: ")
    query = "UPDATE customer SET phone=%s, address=%s WHERE cid=%s"
    cursor.execute(query, (phone, address, cid))
    db.commit()
    print("Customer info updated!\n")
def place_order():
    cid = int(input("Customer ID: "))
    vname = input("Vegetable name: ")
    qty = float(input("Quantity: "))
    cursor.execute("SELECT pricePerKg FROM vegetable WHERE vname=%s", (vname,))
    price = cursor.fetchone()
    if price:
        price = price[0]
        total = price * qty
        cursor.execute("INSERT INTO customer_order(cid,vname,qty,total) VALUES(%s,%s,%s,%s)",
                       (cid, vname, qty, total))
        db.commit()
        order_id = cursor.lastrowid
        cursor.execute("INSERT INTO orders(orderid, cid, dateOfOrder) VALUES(%s,%s,%s)",
                       (order_id, cid, date.today()))
        db.commit()
        print(f" Order placed Total: ₹{total}\n")
    else:
        print("Vegetable not found.\n")
while True:
    print("""
    1. Add Vegetable
    2. Update Price
    3. Customer Register
    4. Update Customer Info
    5. Place Order
    6. Exit
    """)
    choice = input("Enter your choice: ")
    if choice == '1':
        add()
    elif choice == '2':
        update_price()
    elif choice == '3':
       register()
    elif choice == '4':
        update_customer()
    elif choice == '5':
        place_order()
    elif choice == '6':
        print("Thank you!")
        break
    else:
        print("Invalid choice\n") 

