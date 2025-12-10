# Menu Of Reastaurant

menu = {
    'Pizza':80,
    'Pasta':50,
    'Shawarma':70,
    'Burger':60,
    'Fries':50,
    'Coffee':40
}

print("=== Welcome To Our Reastaurant! ===")
print("Pizza: Rs80\nPasta: Rs50\nShawarma: Rs70\nBurger: Rs60\nFries: Rs50\nCoffee: Rs40")

order_total = 0

item_1 = input("Enter The Name Of Your Item You Want: ")
if item_1 in menu:
    order_total += menu[item_1]  
    print(f"Your Item {item_1} is Added to Cart!")
else:
    print(f"Order Item {item_1} is Not Available yet")

another_item = input("Do You Want to Order Another Item? (Yes/No)")
if another_item == "Yes":
    item_2 = input("Enter Another Item For Your Order: ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Item {item_2} Added Succesfully in Your Cart!")
    else:
        print(f"Item {item_2} Is Not Available Currently!")
    print(f"Total amount of Items to pay is {order_total} ")