import json
import time
from datetime import datetime as dt

data = []
cart = []
wish = []
history = []

for item in json.load(open("db.json", encoding="utf-8"))["cards"]:
    data.append(item)

COL_WIDTH = 35
COLS = 3

def render_card_rows(cards, mode="default"):
    """Render cards in a horizontal grid, 3 per row."""
    for i in range(0, len(cards), COLS):
        group = cards[i:i + COLS]
        n = len(group)

        tops     = ["=" * COL_WIDTH] * n
        names    = [f"🃏 Name   : {c['nama']}"[:COL_WIDTH].ljust(COL_WIDTH) for c in group]
        prices   = [f"💰 Price  : Rp {c['harga']:,}"[:COL_WIDTH].ljust(COL_WIDTH) for c in group]
        rarities = [f"⭐ Rarity : {c['rarity']}"[:COL_WIDTH].ljust(COL_WIDTH) for c in group]

        if mode == "default":
            stocks   = [f"📦 Stock  : {c['stok']}"[:COL_WIDTH].ljust(COL_WIDTH) for c in group]
            adds     = [f"🛒Type 'ADD {c['id']}' to add to cart"[:COL_WIDTH].ljust(COL_WIDTH) for c in group]
            wishes   = [f"💖Type 'WISH {c['id']}' to add to wishlist"[:COL_WIDTH].ljust(COL_WIDTH) for c in group]
        elif mode == "cart":
            pass
        elif mode == "history":
            dates = [f"📆 Purchase at : {dt.now().day}/{dt.now().month}/{dt.now().year}"[:COL_WIDTH].ljust(COL_WIDTH) for c in group]

        bots = ["=" * COL_WIDTH] * n
        gap = "   "

        def row(cells): return gap.join(cells)

        print(row(tops))
        print(row(names))
        print(row(prices))
        print(row(rarities))

        if mode == "default":
            print(row(stocks))
            print(row(adds))
            print(row(wishes))
        elif mode == "history":
            print(row(dates))

        print(row(bots))
        print()


def interface(state, dataItems):
    if state == "default":
        render_card_rows(dataItems, mode="default")
        print(f"📖 Type MENU to see menu\n")

    elif state == "found":
        # Single item display stays centered / single column
        card = dataItems
        print("=" * COL_WIDTH)
        print(f"🃏 Name   : {card['nama']}")
        print(f"💰 Price  : Rp {card['harga']:,}")
        print(f"⭐ Rarity : {card['rarity']}")
        print(f"📦 Stock  : {card['stok']}")
        print("=" * COL_WIDTH)
        print(f"📖 Type MENU to see menu\n")


def MenuInput():
    print(f"""
{"="*20}  
  Type in this menu to perform an action 👍
{"="*20}

Type 'SEARCH' to search item/cards

{"="*20}

1. 🛒 Type 'View CART'    to see your cart list 
2. 💖 Type 'View WISH'    to see your wishlist
3. 🧾 Type 'View HISTORY' to see your previous transactions
4. 🚪 Type 'Leave'        to leave PokeStore
5. 📖 Type 'Menu'         to see all menu
6. 🃏 Type 'Cards'        to see all cards product

{"="*20}
    """)


def view(storage, dataItems):
    if storage == "cart":
        render_card_rows(dataItems, mode="cart")

    elif storage == "history":
        render_card_rows(dataItems, mode="history")
        
    elif storage == "wish":
        render_card_rows(dataItems, mode="wish")

def search(search, data):
    found = False
    cardItems = []
    for cards in data:
        if search.lower() in cards["nama"].lower():
            if cards["nama"] not in cardItems:
                cardItems.append(cards)
                found = True
            
    if found:
        render_card_rows(cardItems, mode="default")
        print(f"📖 Type MENU to see menu\n")
        print()
        
    else:
        print("not found")

# --- startup ---
interface("default", data)

while True:
    userInput = input("Insert input: \n >>>>>: ").lower().split()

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
        
    elif userInput[0] == "search":
        userSearch = input("Search... ")
        search(userSearch, data)

    elif userInput[0] == "cards":
        interface("default", data)
        print()

    elif userInput[0] == "leave":
        print("You have left the PokeStore, Thanks and come back again")
        break

    elif userInput[0] == "view" and userInput[1] == "cart":
        if len(cart) < 1:
            print("Blank cart, add items into cart")

        if len(cart) > 0:
            view("cart", cart)
            print("=" * 20, "\n")
            CO_item = input("Checkout cards? [y/n] : ")
            print("=" * 20, "\n")
            if CO_item == "y":
                history = cart.copy()
                print("Success, u can see previous product on 🧾history ")
                time.sleep(1.5)
                cart = []
            else:
                MenuInput()

    elif userInput[0] == "view" and userInput[1] == "wish":
        if len(wish) < 1:
            print("Blank wish, add items into wishlist")
        else:
            view("wish", wish)
            print(f"📖 Type MENU to see menu\n")

    elif userInput[0] == "view" and userInput[1] == "history":
        if len(history) < 1:
            print("Blank hiistory, buy item to see history")
        else:
            view("history", history)
            print(f"📖 Type MENU to see menu\n")
            

    else:
        print("Invalid input")
        continue