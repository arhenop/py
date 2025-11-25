import json
import uuid
import datetime

def save_transaction(items, total):
    receipt_id = str(uuid.uuid4())
    trans = {
        "receipt_id": receipt_id,
        "datetime": str(datetime.datetime.now()),
        "items": items,
        "total": total
    }

    with open("transactions.json", "a") as file:
        file.write(json.dumps(trans) + "\n")

    print("\nSaved to transactions.json")
    print(f"Receipt ID: {receipt_id}\n")

er = 2
et = 2
adminUser = "admin"
adminPass = "1234"

cashierUser = "cashier"
cashierPass = "1234"

products = [
    {"name": "ID Lace", "price": 75},
    {"name": "Logo", "price": 50},
    {"name": "Cartolina", "price": 20},
    {"name": "Bond Paper", "price": 1}
]
while er == 2:  
    et = 2
    user = input("Enter User: ")
    password = input("Enter Password: ")
    if user == adminUser and password == adminPass:
        while et == 2:
            print("====================")
            print("        ADMIN       ")
            print("====================")
            print("1. View Products")
            print("2. Add Product")
            print("3. Change Product Price")
            print("4. Exit")
            choose = int(input("Choose: "))

            if choose == 1:
                s = 1
                print("====================")
                print("      PRODUCTS      ")
                print("====================")
                for i in products:
                    print(s, "." , i['name'], "-  ₱", i['price'])
                    s += 1

            elif choose == 2:
                name = input("Enter Product Name: ")
                price = input("Enter Price: ")
                if price.isdigit():
                    products.append({"name": name, "price": int(price)})
                    print(name, "has been added!")
                else:
                    print("Invalid Price!")

            elif choose == 3:
                for i in products:
                    s = 1
                    print(s, i['name'], "-  ₱", i['price'])
                    s += 1
                name = input("Enter Product Name: ")
                price = input("New Price: ")
                if price.isdigit():
                    for i in products:
                        if i["name"].lower() == name.lower():
                            i["price"] = int(price)
                            if i["name"].lower() == name.lower():
                                print("Price has been updated!")
                            else: 
                                print("There's no such product!")
                elif name not in products:
                    print("There's no such product")
                else:
                    print("Invalid Price")

            elif choose == 4:
                print("1. Back to login")
                print("2. Exit Program")
                choose2 = int(input("Choose: "))   
                if choose2 == 1:
                    et = 1  
                elif choose2 == 2:
                    er = 1  
                    et = 1  
                else:
                    print("Invalid Input!")
            else:
                print("Invalid Input")

    

    elif user == cashierUser and password == cashierPass:
        while et == 2: 
            print("====================")
            print("       CASHIER      ")
            print("====================")
            print("1. Add Item to Cart")
            print("2. Logout")
            choose = int(input("Choose: "))
            if choose == 1:
                cart = []
                total = 0
                print("====================")
                print("      PRODUCTS      ")
                print("====================")
                print("Type \"Done\" if you're Finish")
                s = 1
                for i in products:
                    print(s, i['name'], "-  ₱", i['price'])
                    s += 1
                while True:
                    item = input("Choose product: ")
                    if item.lower() == "done":
                        break
                    if item.lower() == "cancel":
                        cart.clear()
                        total = 0
                        print("Cart has been Cleared!")
                        break
                    for i in products:
                        if i["name"].lower() == item.lower():
                            qty = input("Quantity: ")
                            if not qty.isdigit():
                                print("Invalid Quanity!")
                                continue
                            qty = int(qty)
                            cost = i["price"] * qty
                            cart.append({
                                "name": i["name"],
                                "price": i["price"],
                                "qty": qty,
                                "total": cost
                            })
                            total += cost
                            if i["name"].lower() == item.lower():
                                print("Added {qty} x {i['name']} = ₱{cost}")
                            else:
                                print("There's no such product")
                    
                print("\n===== RECEIPT =====")
                for c in cart:
                    print(f"{c['name']} x{c['qty']} - ₱{c['total']}")
                print("-------------------")
                print(f"TOTAL: ₱{total}")
                print("===================\n")

                save_transaction(cart, total)
                    
            elif choose == 2:
                print("1. Back to login")
                print("2. Exit Program")
                choose2 = int(input("Choose: "))   
                if choose2 == 1:
                    et = 1  
                elif choose2 == 2:
                    er = 1  
                    et = 1  
                else:
                    print("Invalid Input!")
            else:
                print("Invalid Input!")
    else:
        print("Invalid User or Password!")