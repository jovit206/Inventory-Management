import mysql.connector
import csv
import matplotlib.pyplot as plt

# -------- CONNECT --------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="pass",
    database="inventory_db"
)

cursor = conn.cursor()

# -------- FUNCTIONS --------

def add_product():
    name = input("Enter product name: ")
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    query = "INSERT INTO products (name, quantity, price) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, qty, price))
    conn.commit()
    print("✅ Product added!")

def view_products():
    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()

    print("\nID | Name | Qty | Price")
    print("-" * 30)

    total_value = 0

    for row in data:
        pid, name, qty, price = row
        total_value += qty * price
        print(f"{pid} | {name} | {qty} | {price}")

    print("\n💰 Total Inventory Value:", total_value)

def search_product():
    name = input("Enter product name to search: ")

    query = "SELECT * FROM products WHERE name LIKE %s"
    cursor.execute(query, ("%" + name + "%",))
    data = cursor.fetchall()

    if data:
        for row in data:
            print(row)
    else:
        print("❌ Not found")

def update_quantity():
    pid = int(input("Enter product ID: "))
    new_qty = int(input("Enter new quantity: "))

    query = "UPDATE products SET quantity=%s WHERE id=%s"
    cursor.execute(query, (new_qty, pid))
    conn.commit()
    print("✅ Updated!")

def delete_product():
    pid = int(input("Enter product ID: "))

    query = "DELETE FROM products WHERE id=%s"
    cursor.execute(query, (pid,))
    conn.commit()
    print("✅ Deleted!")

def low_stock():
    cursor.execute("SELECT * FROM products WHERE quantity < 5")
    data = cursor.fetchall()

    print("\n⚠️ Low Stock Items:")
    for row in data:
        print(row)

def export_csv():
    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()

    with open("inventory.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Quantity", "Price"])
        writer.writerows(data)

    print("📁 Exported to inventory.csv")

def show_graph():
    cursor.execute("SELECT name, quantity, price FROM products")
    data = cursor.fetchall()

    names = []
    values = []

    for name, qty, price in data:
        names.append(name)
        values.append(qty * price)  # total value

    plt.figure()
    plt.bar(names, values)
    plt.xlabel("Products")
    plt.ylabel("Total Value")
    plt.title("Inventory Value per Product")
    plt.xticks(rotation=45)
    plt.show()

# -------- MENU --------

while True:
    print("\n=== Inventory System ===")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Quantity")
    print("5. Delete Product")
    print("6. Low Stock Alert")
    print("7. Export to CSV")
    print("8. Show Inventory Graph")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        search_product()
    elif choice == "4":
        update_quantity()
    elif choice == "5":
        delete_product()
    elif choice == "6":
        low_stock()
    elif choice == "7":
        export_csv()
    elif choice == "8":
       show_graph()
    elif choice == "9":
       print("Exiting...")
       break
    else:
        print("❌ Invalid choice")