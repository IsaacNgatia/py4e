# Simple Shopping Cart using Lists

cart = []  # empty list for items

while True:
    print("\n--- Shopping Cart ---")
    print("1. Add item")
    print("2. Remove item")
    print("3. View cart")
    print("4. Checkout & Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        item = input("Enter item to add: ")
        cart.append(item)
        print(f"✅ {item} added to cart.")

    elif choice == "2":
        item = input("Enter item to remove: ")
        if item in cart:
            cart.remove(item)
            print(f"❌ {item} removed from cart.")
        else:
            print("⚠️ Item not found in cart.")

    elif choice == "3":
        if cart:
            print("🛒 Your cart:", cart)
        else:
            print("🛒 Your cart is empty.")

    elif choice == "4":
        print("\nFinal Cart:", cart)
        print("✅ Checkout complete. Thank you for shopping!")
        break

    else:
        print("Invalid choice, please try again.")