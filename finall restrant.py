name = "Yusuf Oasis"
menu = {
    "falafel wrap": 2.50,
    "baba ganoush": 3,
    "baklava": 1,
    "arabic tea": 0.50
}

print(f"Welcome to {name}")
print("Menu:")
for item, price in menu.items():
    print(f"{item} - ${price}")

order = input("What would you like to order? ").lower()
quantity = int(input("How many would you like to order? "))

if order in menu:
    price = menu[order]
    total = price * quantity
    print(f"Total price is - ${total:.2f}")
else:
    print("Item not available 😕")