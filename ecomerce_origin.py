# import requests

# url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url)

# if response.status_code == 200:
#     data = response.json()
#     print(data)
# else:
#     print("Error:", response.status_code)

import json
import time
from datetime import datetime as dt

data = []
cart = []
wish = []
history = []


for item in json.load(open("db.json", encoding="utf-8"))["cards"]:
    data.append(item)
    
def interface(state,dataItems):
    if state == "default":
        for card in dataItems:
            print("=" * 35)
            print(f"🃏 Name   : {card['nama']}")
            print(f"💰 Price  : Rp {card['harga']:,}")
            print(f"⭐ Rarity : {card['rarity']}")
            print(f"📦 Stock   : {card['stok']}")
            print(f"🛒Type 'ADD {card['id']}' to add this item to cart")
            print(f"💖Type 'WISH {card['id']}' to add this item to wishlist")
            print("=" * 35)
            print(f"📖Type MENU to see menu")
            print()
    elif state == "found":
        print("=" * 35)
        print(f"🃏 Name   : {dataItems['nama']}")
        print(f"💰 Price  : Rp {dataItems['harga']:,}")
        print(f"⭐ Rarity : {dataItems['rarity']}")
        print(f"📦 Stock   : {dataItems['stok']}")
        print("=" * 35)
        print(f"📖Type MENU to see menu")
        print()
        

interface("default",data)

def MenuInput():
    print(f"""
          {"="*20}  
            Type in this menu to perform an action 👍
          {"="*20}
          
          Type 'SEARCH' to search item/cards
          
          {"="*20}
          
          1. 🛒Type 'View CART' to see your cart list 
          2. 💖Type 'View WISH' to see your wishlist
          3. 🧾Type 'View HISTORY' to see your previous transactions
          4. 🚪Type 'Leave' to leave PokeStore
          5. 📖Type 'Menu' to see all menu
          6. 🃏Type 'Cards' to see all cards product
          
          {"="*20}
          """)

MenuInput()

def view(storage,dataItems):
    if storage == "cart":
        for card in dataItems:
            print("=" * 35)
            print(f"🃏 Name   : {card['nama']}")
            print(f"💰 Price  : Rp {card['harga']:,}")
            print(f"⭐ Rarity : {card['rarity']}")
            print("=" * 35)
            print(f"📖Type MENU to see menu")
            print()
            
    elif storage == "history":
        for card in dataItems:
            print("=" * 35)
            print(f"🃏 Name   : {card['nama']}")
            print(f"💰 Price  : Rp {card['harga']:,}")
            print(f"📆 Purchase at : {dt.now().day}/{dt.now().month}/{dt.now().year}")
            print("=" * 35)
            print(f"📖Type MENU to see menu")
            print()

while True:   
    userInput = input("Insert input: \n >>>>>: ").lower().split()
    
    # print(userInput)
    # print(kata)
    
    if userInput[0] == "add" and userInput[1]:
        product = next((k for k in data if k["id"] == userInput[1].upper()), None)
        cart.append(product)
        print("success add to cart")
        
        
    elif userInput[0] == "wish" and userInput[1]:
        product = next((k for k in data if k["id"] == userInput[1].upper()), None)
        wish.append(product)
        print("success add to wishlist")
        
    
        
    elif userInput[0] == "menu":
        MenuInput()
        
    elif userInput[0] == "cards":
        interface("default", data)
        print()
    
    elif userInput[0] == "leave":
        print("You have left the PokeStore, Thanks and come back again")
        break
    
    elif userInput[0] == "view" and userInput[1] == "cart":
        if len(cart) < 1 :
            print("Blank cart, add items into cart")
            
        if len(cart) > 0:
            view("cart",cart)
            print("="*20, "\n")
            CO_item = input("Checkout cards? [y/n] : ")
            print("="*20, "\n")
            if CO_item == "y":
                history = cart.copy()
                print("Success, u can see previous product on 🧾history ")
                time.sleep(1.5)
                cart = []
                
            else:
                MenuInput()
                
    elif userInput[0] == "view" and userInput[1] == "wish":
        if len(wish) < 1 :
            print("Blank wish, add items into wishlist")
            
        else:
            interface("found", data)
            
    elif userInput[0] == "view" and userInput[1] == "history":
        if len(history) < 1 :
            print("Blank hiistory, buy item to see history")
            
        else:
            view("history",history)
            
    
    else:
        print("Invalid input")
        continue

    
