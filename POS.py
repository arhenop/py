import os
import uuid
import json
import datetime

def load_transactions():
    data = []
    with open("transactions.json", "r") as f:
        for line in f:
            line = line.strip()
            if line:
                data.append(json.loads(line))
    return data

transanction = load_transactions()

def save_transaction(items, total, method):
    receipt_id = str(uuid.uuid4())
    trans = {
        "receipt_id": receipt_id,
        "datetime": str(datetime.datetime.now()),
        "items": items,
        "total": total,
        "method": method
    }

    with open("transactions.json", "a") as file:
        file.write(json.dumps(trans) + "\n")

    print("\nSaved to transactions.json")
    print(f"Receipt ID: {receipt_id}\n")

def clear():
    os.system("cls")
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
    clear()
    user = input("Enter User: ")
    password = input("Enter Password: ")
    if user == adminUser and password == adminPass:
        clear()
        while et == 2:
            print("====================")
            print("        ADMIN       ")
            print("====================")
            print("1. View Transaction History")
            print("2. Exit")

            choose = int(input("Choose: "))

            if choose == 1:
                print("====================")

                transanction = load_transactions()  # refresh list
                if not transanction:
                    print("No transactions found.")
                    continue

                print("LIST OF RECEIPT IDs:")
                for index, item in enumerate(transanction, start=1):
                    print(f"{index}. {item['receipt_id']}")

                print("====================")
                choice = input("Select a transaction number to view: ")

                if not choice.isdigit():
                    print("Invalid input!")
                    continue

                choice = int(choice)

                if choice < 1 or choice > len(transanction):
                    print("Invalid selection!")
                    continue

                selected = transanction[choice - 1]
                clear()
                print("\n===== TRANSACTION DETAILS =====")
                print(f"Receipt ID: {selected['receipt_id']}")
                print(f"Datetime:   {selected['datetime']}")
                print("Items:")
                for item in selected["items"]:
                    print(f" - {item['name']} x{item['qty']} = ₱{item['total']}")
                print(f"TOTAL: ₱{selected['total']}")
                print(f"Paid Using {selected['method']}")
                print("===============================\n")
        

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
                print("Invalid Input")

    

    elif user == cashierUser and password == cashierPass:
        clear()
        while et == 2: 
            print("====================")
            print("       CASHIER      ")
            print("====================")
            print("1. Add Item to Cart")
            print("2. Logout")
            choose = int(input("Choose: "))
            if choose == 1:
                clear()
                cart = []
                total = 0
                print("====================")
                print("      PRODUCTS      ")
                print("====================")
                print("Type \"Done\" if you're Finish, \"clear\" to Clear Cart, \"view\" to View Cart, or \"cancel\" to cancel and go back to menu")
                for i in products:
                    print(i['name'], "-  ₱", i['price'])
                while True:
                    item = input("Choose product: ")
                    if item.lower() == "view":
                        print("===== CART =====")
                        for i in cart:
                            print(i['name'], "x", i['qty'], "- ₱", i['total'], )
                        print("=================")
                    if item.lower() == "done":
                        if cart == []:
                            print("Cart is empty")
                        else:
                            clear()
                            print("How would you like to pay?")
                            print("type \"Cash\" if cash and \"Card\" if through virtual or card and \"cancel\" to Cancel")
                            method = input("Please Choose: ")
                            method = method.lower()
                            if method.lower() == "cancel":
                                print("===== CART =====")
                                for i in cart:
                                    print(i['name'], "x", i['qty'], "- ₱", i['total'], )
                                print("=================")
                                print("Type \"Done\" if you're Finish, \"clear\" to Clear Cart, \"view\" to View Cart, or \"cancel\" to cancel and go back to menu")
                                for i in products:
                                    print(i['name'], "-  ₱", i['price'])
                                continue
                            elif method.lower() == "cash" and "card":
                                print("\n===== RECEIPT =====")
                                for c in cart:
                                    print(f"{c['name']} x{c['qty']} - ₱{c['total']}")
                                print("-------------------")
                                print(f"TOTAL: ₱{total}")
                                print("Payment Method:", method)
                                print("===================")
                                save_transaction(cart, total, method)
                                break
                            else:
                                print("invalid method")
                                print("===== CART =====")
                                for i in cart:
                                    print(i['name'], "x", i['qty'], "- ₱", i['total'], )
                                print("=================")
                                print("Type \"Done\" if you're Finish, \"clear\" to Clear Cart, \"view\" to View Cart, or \"cancel\" to cancel and go back to menu")
                                for i in products:
                                    print(i['name'], "-  ₱", i['price'])
                    if item.lower() == "clear":
                        cart.clear()
                        total = 0
                        clear()
                        print("Cart has been Cleared!")
                        print("Type \"Done\" if you're Finish, \"clear\" to Clear Cart, \"view\" to View Cart, or \"cancel\" to cancel and go back to menu")
                        for i in products:
                            print(i['name'], "-  ₱", i['price'])
                        continue
                    if item.lower() == "cancel":
                        clear()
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
                                print(f"Added {qty} x {i['name']} = ₱{cost}")
                            else:
                                print("There's no such product")
                    
            elif choose == 2:
                clear()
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