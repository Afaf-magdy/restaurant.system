egyptian_menu = {
    "koshri": {"price": 30, "stock": 5},
    "mahshi": {"price": 100, "stock": 10},
    "kofta": {"price": 150, "stock": 8}
}

italian_menu = {
    "pizza": {"price": 150, "stock": 6},
    "pasta": {"price": 200, "stock": 4},
    "lazania": {"price": 130, "stock": 8}
}

dessert_menu = {
    "konafa": {"price": 140, "stock": 5},
    "donats": {"price": 200, "stock": 7},
    "basbosa": {"price": 120, "stock": 4},
    "termasio": {"price": 250, "stock": 6}
}

drink_menu = {
    "water": {"price": 25, "stock": 9},
    "pepsi": {"price": 25, "stock": 8},
    "tea": {"price": 30, "stock": 7},
    "orange_juice": {"price": 40, "stock": 6}
}

menus = {
    "egyptian": egyptian_menu,
    "italian": italian_menu,
    "dessert": dessert_menu,
    "drinks": drink_menu
}

staff = [
    {"name": "omar", "age": 23, "gender": "male", "salary": 2350, "position": "waiter"},
    {"name": "sara", "age": 20, "gender": "female", "salary": 3000, "position": "Cashier"},
    {"name": "ahmed", "age": 25, "gender": "male", "salary": 2000, "position": "waiter"},
    {"name": "ali", "age": 30, "gender": "male", "salary": 6000, "position": "chef"},
    {"name": "mariam", "age": 32, "gender": "female", "salary": 2500, "position": "waiter"},
    {"name": "sama", "age": 28, "gender": "female", "salary": 5000, "position": "chef"}
]

tables = {
    "Family": {"chairs": 6, "reserved": 0},
    "Single": {"chairs": 2, "reserved": 0}
}

customers = {}
reservations = []
total_earnings = 0

def show_menu():
    print("\n📋 Menu:")
    for category, items in menus.items():
        print(f"\n--- {category} ---")
        for item, details in items.items():
            stock_status = "" if details['stock'] > 0 else "(Out of stock)"
            print(f"{item}: {details['price']} EGP | Stock: {details['stock']} {stock_status}")

def place_order():
    global total_earnings
    name = input("Enter customer name: ")
    phone = input("Enter customer phone: ")

    if name in customers:
        customers[name]["visits"] += 1
    else:
        customers[name] = {"phone": phone, "visits": 1}

    order_total = 0
    order_items = []

    while True:
        show_menu()
        item = input("Enter item name (or 'done' to finish): ")
        if item.lower() == "done":
            break
        found = False
        for menu in menus.values():
            if item in menu:
                found = True
                if menu[item]["stock"] > 0:
                    try:
                        qty = int(input(f"Enter quantity for {item}: "))
                        if qty <= menu[item]["stock"]:
                            cost = menu[item]["price"] * qty
                            order_total += cost
                            order_items.append((item, qty, cost))
                            menu[item]["stock"] -= qty
                        else:
                            print("Not enough stock.")
                    except ValueError:
                        print("Enter a valid number.")
                else:
                    print("Item out of stock.")
        if not found:
            print("Item not found.")

    discount = 0
    if order_total > 200:
        discount = 0.20
    elif order_total > 150:
        discount = 0.15
    elif order_total > 100:
        discount = 0.10
    elif order_total > 50:
        discount = 0.05

    final_total = order_total - (order_total * discount)
    total_earnings += final_total

    print("\n🧾 Order Summary:")
    for i in order_items:
        print(f"{i[1]}x {i[0]} = {i[2]} EGP")
    print(f"Subtotal: {order_total} EGP")
    print(f"Discount: {int(discount*100)}%")
    print(f"Total: {final_total} EGP ")

def make_reservation():
    name = input("Enter customer name: ")
    table_type = input("Enter table type (Family/Single): ")
    date = input("Enter date (YYYY-MM-DD): ")
    time = input("Enter time (HH:MM): ")

    if table_type not in tables:
        print("Invalid table type.")
        return

    if tables[table_type]["reserved"] >= tables[table_type]["chairs"]:
        print(f"No {table_type} tables available.")
        return

    for r in reservations:
        if r["date"] == date and r["time"] == time and r["table_type"] == table_type:
            print("This table is already reserved at that time.")
            return

    reservations.append({
        "name": name,
        "table_type": table_type,
        "date": date,
        "time": time
    })
    tables[table_type]["reserved"] += 1
    print("Reservation confirmed!")

def view_reservations():
    print("Reservations:")
    if not reservations:
        print("No reservations yet.")
    else:
        for r in reservations:
            print(f"{r['name']} reserved {r['table_type']} on {r['date']} at {r['time']}")

def edit_reservation():
    name = input("Enter customer name to edit reservation: ")
    for r in reservations:
        if r["name"] == name:
            print("Reservation found! Enter new details:")
            r["table_type"] = input("Enter new table type (Family/Single): ")
            r["date"] = input("Enter new date (YYYY-MM-DD): ")
            r["time"] = input("Enter new time (HH:MM): ")
            print("Reservation updated.")
            return
    print("Reservation not found.")

def cancel_reservation():
    name = input("Enter customer name to cancel reservation: ")
    for r in reservations:
        if r["name"] == name:
            reservations.remove(r)
            tables[r["table_type"]]["reserved"] -= 1
            print("Reservation cancelled.")
            return
    print("Reservation not found.")

def search_item():
    item = input("Enter item name to search: ")
    for category, menu in menus.items():
        if item in menu:
            print(f"{item} found in {category}: {menu[item]['price']} EGP | Stock: {menu[item]['stock']}")
            return
    print("Item not found.")

def end_of_day_report():
    print("End of Day Report:")
    print(f"Total Earnings: {total_earnings} EGP")
    print("Employees:")
    for s in staff:
        print(f"{s['name']} - {s['position']}, Salary: {s['salary']} EGP")
    print("Remaining Stock:")
    for category, menu in menus.items():
        for item, details in menu.items():
            print(f"{item}: {details['stock']} left")
    print("Customers:")
    for c, d in customers.items():
        print(f"{c} ({d['phone']}), Visits: {d['visits']}")
    print("Reservations:")
    if not reservations:
        print("No reservations.")
    else:
        for r in reservations:
            print(f"{r['name']} reserved {r['table_type']} on {r['date']} at {r['time']}")
    print("\n🪑 Tables Status:")
    for t, d in tables.items():
        print(f"{t} Table - Chairs: {d['chairs']}, Reserved: {d['reserved']}")

def main_menu():
    while True:
        print("\nRestaurant System")
        print("1. Place Order")
        print("2. Make Reservation")
        print("3. View Reservations")
        print("4. Edit Reservation")
        print("5. Cancel Reservation")
        print("6. Search Menu Item")
        print("7. End of Day Report")
        print("8. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            place_order()
        elif choice == "2":
            make_reservation()
        elif choice == "3":
            view_reservations()
        elif choice == "4":
            edit_reservation()
        elif choice == "5":
            cancel_reservation()
        elif choice == "6":
            search_item()
        elif choice == "7":
            end_of_day_report()
        elif choice == "8":
            print("Exiting system")
            break
        else:
            print("Invalid choice.")

main_menu()
